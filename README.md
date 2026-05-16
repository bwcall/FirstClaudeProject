# People CSV Splitter

A small Python utility that splits a CSV dataset of people by gender into separate files.

## Dataset

`people.csv` contains 400 rows with the following columns:

| Column | Description |
|--------|-------------|
| `Name` | Full name |
| `Age` | Age (18–85) |
| `Gender` | `Male` or `Female` |

## Usage

```bash
python3 split_by_gender.py
```

Outputs `people_male.csv` and `people_female.csv` in the same directory. The source file `people.csv` is never modified.

## Requirements

Python 3 — no external dependencies, uses the standard library `csv` module only.
