# Text Analyzer & Word Frequency Counter

A Python 3 command-line text analysis utility that cleans punctuation, normalizes casing, counts word occurrences using a dictionary or `collections.Counter`, and surfaces top recurring words.

## Overview

This project provides a modular, readable foundation for analyzing raw text in Python. It prepares text by standardizing case and stripping punctuation before tokenizing words and ranking frequencies, making it straightforward to extend with file input, stop-word filtering, or exportable reports.

## Planned Features

- **Punctuation Cleaning:** Remove unwanted punctuation characters so words are not split or distorted by trailing symbols.
- **Case Normalization:** Convert text to lowercase (`str.lower()`) so words like `"Python"` and `"python"` are counted together.
- **Word Frequency Counting:** Track occurrences cleanly using a standard Python dictionary or `collections.Counter`.
- **Top Words Ranking:** Extract and display the most frequent words along with their counts.
- **CLI Workflow:** Accept text input directly from the terminal and print structured analysis results.

## Project Structure

```text
.
├── main.py           # Entry point and text analysis logic
├── .gitignore        # Ignored Python cache, virtual environment, and OS files
└── README.md         # Project documentation