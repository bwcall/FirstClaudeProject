# People CSV Filter

A command-line utility to filter a CSV dataset of 400 people by gender, age, and name.

## Usage

```bash
python3 filter_people.py [OPTIONS]
```

All flags are optional and can be combined freely.

| Flag | Description |
|------|-------------|
| `--gender Male\|Female` | Filter by gender |
| `--min-age N` | Include rows where Age >= N |
| `--max-age N` | Include rows where Age <= N |
| `--name TEXT` | Case-insensitive substring match on Name |
| `--input FILE` | Source file (default: `people.csv`) |
| `--output FILE` | Write results to a file instead of stdout |

## Examples

```bash
# All females aged 60–70, saved to a file
python3 filter_people.py --gender Female --min-age 60 --max-age 70 --output senior_women.csv

# Everyone with "Smith" in their name, printed to terminal
python3 filter_people.py --name Smith

# Males under 25
python3 filter_people.py --gender Male --max-age 25
```

## Dataset

`people.csv` — 400 rows, columns: `Name`, `Age` (18–85), `Gender`.

## Requirements

Python 3 — no external dependencies.
