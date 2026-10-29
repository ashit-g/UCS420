import argparse
import os
from pathlib import Path
import re

import pandas as pd
import requests
from rapidocr_onnxruntime import RapidOCR
from rapidocr_onnxruntime.utils.load_image import LoadImageError


def read_local(image_path):
    ocr = RapidOCR()
    results, _ = ocr(str(image_path))
    # Each OCR result contains the text box, recognized text, and score.
    return [(text, score) for box, text, score in (results or [])]


def read_with_landingai(image_path):
    api_key = os.getenv("VISION_AGENT_API_KEY")
    if not api_key:
        raise ValueError("Set VISION_AGENT_API_KEY before using --landingai.")

    with image_path.open("rb") as photo:
        response = requests.post(
            "https://api.ade.landing.ai/v2/parse",
            headers={"Authorization": f"Bearer {api_key}"},
            files={"document": photo},
            timeout=90,
        )
    response.raise_for_status()
    text = response.json()["markdown"]
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    return [(line.strip(), None) for line in text.splitlines() if line.strip()]


def find_fields(lines):
    headings = {
        "Medicine name": r"(?:medicine(?: name)?|product name|drug name)(?=\s*[:#])",
        "Active ingredient": r"active ingredients?",
        "Strength": r"strength",
        "Batch / lot": r"(?:batch|lot)(?:\s+(?:number|no\.?))?",
        "Expiry": r"(?:exp|expiry|expiration)(?:\s+date)?|use by",
        "Directions": r"directions(?: for use)?",
        "Warnings": r"warnings?|caution",
        "Storage": r"storage",
    }
    values = {field: [] for field in headings}
    for line, score in lines:
        text = line.replace("*", "").lstrip("#> -")
        for field, heading in headings.items():
            match = re.match(rf"^(?:{heading})(?!\w)", text, re.IGNORECASE)
            if match:
                value = text[match.end():].lstrip(" :.#-").strip()
                if value:
                    values[field].append(format_line(value, score))
                break
        else:
            # Strength can appear on the bottle as a line of its own.
            if re.fullmatch(r"\d+(?:[.,]\d+)?\s*(?:mcg|µg|μg|mg|g|iu|units?)"
                            r"(?:\s*/\s*(?:\d+\s*)?mL)?", text, re.IGNORECASE):
                values["Strength"].append(format_line(text, score))
            elif re.match(r"^store\s+", text, re.IGNORECASE):
                values["Storage"].append(format_line(text, score))

    return pd.DataFrame({
        "Field": list(values),
        "Read from label": [" | ".join(items) or "No matching text found"
                            for items in values.values()],
    })


def format_line(line, score):
    if score is not None and score < 0.80:
        return f"{line} [check photo: OCR score {score:.0%}]"
    return line


def main():
    parser = argparse.ArgumentParser(description="Read text from a medicine-bottle label.")
    parser.add_argument("image", type=Path, help="Path to a JPG or PNG label photo")
    parser.add_argument("--landingai", action="store_true", help="Send the image to LandingAI")
    args = parser.parse_args()

    if not args.image.is_file():
        parser.error(f"Image not found: {args.image}")
    if args.image.suffix.lower() not in {".png", ".jpg", ".jpeg"}:
        parser.error("Choose a JPG or PNG image.")

    try:
        if args.landingai:
            lines = read_with_landingai(args.image)
        else:
            lines = read_local(args.image)
    except (OSError, ValueError, KeyError, LoadImageError, requests.RequestException) as error:
        parser.exit(1, f"Could not read the image: {error}\n")

    if not lines:
        print("No text found. Try a closer, well-lit photo.")
        return

    print("MATCHING LABEL FIELDS")
    print(find_fields(lines).to_string(index=False, justify="left"))
    print("\nFULL TRANSCRIPTION")
    for line, score in lines:
        print(format_line(line, score))
    print("\nCompare the transcription with the original bottle label.")


if __name__ == "__main__":
    main()
