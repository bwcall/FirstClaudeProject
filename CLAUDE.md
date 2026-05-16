# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

A data utility project with two interfaces over the same dataset (`people.csv`, 400 rows): a CLI filter script and a FastAPI web app.

## Running the web app

```bash
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000
```

- **`/`** — filter UI (gender dropdown, age range, name search)
- **`/api/people`** — JSON API with the same query parameters
- **`/docs`** — interactive API explorer

## Running the CLI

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

## Architecture

`app.py` and `filter_people.py` share the same filtering logic independently — `filter_people()` in `app.py` mirrors the CLI behaviour. Age query parameters are accepted as strings and parsed via `parse_int()` so empty form fields are treated as unset rather than causing validation errors.

Templates live in `templates/index.html`. The form uses a JS `submitFilters` handler to strip blank fields before submission, keeping URLs clean.

## Data files

| File | Description |
|------|-------------|
| `people.csv` | Source dataset — 400 rows, columns: `Name`, `Age`, `Gender` |

Any output CSVs from the CLI are generated on demand and are not committed to the repo.
