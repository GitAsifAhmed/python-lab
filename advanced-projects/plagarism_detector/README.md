# Plagiarism Detector

A modular desktop application built with Python and PyQt5 that compares two documents using **TF-IDF + Cosine Similarity** and **sentence-level fuzzy matching** (`difflib`) to flag copied or lightly edited text.

## Architecture & How Modules Connect

```text
plagiarism_detector/
├── main.py          # PyQt5 GUI, highlighting, and user controls
├── detector.py      # TF-IDF scoring and sentence-level matching engine
├── file_parser.py   # Extracts text from .txt, .pdf, and .docx files
└── reporter.py      # Exports analysis results to CSV
```

1. **Input (`file_parser.py` → `main.py`):**
   Users paste text directly or load `.txt`, `.pdf` (`pypdf`), or `.docx` (`python-docx`) files. `file_parser.py` extracts the plain text and loads it into the side-by-side editors in `main.py`.

2. **Analysis (`main.py` → `detector.py`):**
   When **Check Plagiarism** is clicked, `main.py` passes both texts and the threshold slider value to `detector.py`. It computes:
   * **TF-IDF Lexical Score:** Overall vocabulary overlap using cosine similarity.
   * **Sentence Coverage:** Matches each submission sentence against the source text using `SequenceMatcher` and flags lines meeting the threshold.
   * **Overall Score:** Combines both signals via $(0.6 \times \text{TF-IDF}) + (0.4 \times \text{Sentence Coverage})$.

3. **Display (`detector.py` → `main.py`):**
   `main.py` uses the returned results to update the score progress bars, populate the matches table, and highlight flagged sentences in the submission box (red for High severity $\ge 85\%$, amber for Medium).

4. **Export (`main.py` → `reporter.py`):**
   Clicking **Export CSV Report** passes the analysis dictionary to `reporter.py`, which writes the summary scores, timestamp, and matched sentences to a `.csv` file.

## Run

```bash
python main.py
```