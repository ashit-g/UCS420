# 🧠 UCS420 — Cognitive Computing

<p align="center">
  <b>Assignment Submissions Repository</b><br>
  Thapar Institute of Engineering & Technology
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Course-UCS420-blue?style=for-the-badge">
  <img src="https://img.shields.io/badge/Python-3.x-yellow?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/NumPy-Computing-013243?style=for-the-badge&logo=numpy&logoColor=white">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white">
</p>

---

## 👨‍🎓 Student Details

| **Field** | **Details** |
|---|---|
| **Student Name** | Ashit Gupta |
| **Roll Number** | `1024170203` |
| **Batch** | `3Q12` |
| **Course Code** | `UCS420` |
| **Course** | Cognitive Computing |

---

## Assignments

This repository contains the UCS420 Cognitive Computing lab submissions, from Python and numerical computing exercises to NLP, OCR, and knowledge-based assistants.

| Assignment | Submission | Topics |
|---|---|---|
| 1 | [Python exercises](assignment1) | Variables, arithmetic, conditionals, loops, and functions |
| 2 | [Python data structures](assignment2) | Lists, tuples, sets, dictionaries, and random numbers |
| 3 | [pandas notebook](Assignment3.ipynb) | DataFrame indexing, Iris CSV, and employee data analysis |
| 4 | [FAQ exercises](assignment4/) | pandas FAQ data, keyword scoring, category filters, and CSV export |
| 5 | [NumPy exercises](Assignment5/) | Array operations, indexing, reshaping, and summary statistics |
| 6 | [NumPy notebook](assignment6.ipynb) | Vectorization, Boolean indexing, copies and views, and ordinary least squares |
| 7 | [NLP preprocessing notebook](Assignment7.ipynb) | Tokenization, regular expressions, stopwords, stemming, lemmatization, and corpus statistics |
| 8 | [NLP and text modeling notebook](Assignment8.ipynb) | Bag of words, TF-IDF, Jaccard and cosine similarity, sentiment, word clouds, and LSTM text generation |
| 9 | [Medicine label reader](assignment9/read_label.py) · [sample image](assignment9/sample-label.png) | OCR, regular-expression field extraction, pandas output, and optional LandingAI parsing |
| 10 | [Knowledge-based assistant notebook](assignment10.ipynb) | Diabetes-care example with a taxonomy, TF-IDF intent classification, evaluation, and rule-based responses |

## Running the submissions

Use Python 3 and open the `.ipynb` files in Jupyter Notebook or JupyterLab. Install the libraries imported by the assignment you want to run.

- Assignments 1 and 2 are Python files with no file extension. Run them from the repository root with `python assignment1` or `python assignment2`. The NumPy exercises in Assignment 5 use the same format, for example `python Assignment5/Q1`.
- Assignment 3 expects the Iris dataset as `Iris.csv` in the notebook's working directory. The notebook generates the employee CSVs.
- Assignment 4 uses a shared pandas DataFrame. Run `q1` before the other exercises in the same Python session.
- The NLP notebooks include NLTK data downloads. Assignment 8 also uses TensorFlow for its final LSTM exercise. Type `exit` to stop Assignment 10's interactive prompt.

### Assignment 9 · Medicine label reader

Run these commands from the repository root using Python 3.12.

```sh
python -m pip install pandas requests rapidocr-onnxruntime==1.4.4
python assignment9/read_label.py assignment9/sample-label.png
```

The script prints a table of detected fields and the full transcription. To send the sample to LandingAI for parsing, set `VISION_AGENT_API_KEY` in your environment and run the same command with `--landingai`.
