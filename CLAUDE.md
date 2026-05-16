# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

A small data utility project. It contains a generated CSV dataset of 400 people (`people.csv`) and a script that splits it by gender.

## Running the script

```bash
python3 split_by_gender.py
```

Reads `people.csv` and writes `people_male.csv` and `people_female.csv` into the same directory. The original file is never modified.

## Data files

| File | Description |
|------|-------------|
| `people.csv` | Source dataset — 400 rows, columns: `Name`, `Age`, `Gender` |
| `people_male.csv` | Male subset (generated) |
| `people_female.csv` | Female subset (generated) |

`people_male.csv` and `people_female.csv` are outputs — they can be regenerated at any time by running the script.
