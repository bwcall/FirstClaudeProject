# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

A small data utility project. It contains a generated CSV dataset of 400 people (`people.csv`) and a CLI filter script (`filter_people.py`).

## Running the script

```bash
python3 filter_people.py [OPTIONS]
```

All flags are optional and combinable. With no flags, all 400 rows are returned.

| Flag | Description |
|------|-------------|
| `--gender Male\|Female` | Filter by gender |
| `--min-age N` | Include rows where Age >= N |
| `--max-age N` | Include rows where Age <= N |
| `--name TEXT` | Case-insensitive substring match on Name |
| `--input FILE` | Source file (default: `people.csv`) |
| `--output FILE` | Write to file instead of stdout |

## Data files

| File | Description |
|------|-------------|
| `people.csv` | Source dataset — 400 rows, columns: `Name`, `Age`, `Gender` |

Any output CSVs are generated on demand and are not committed to the repo.
