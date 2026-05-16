import csv
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "people.csv"
TEMPLATES_DIR = BASE_DIR / "templates"

app = FastAPI(title="People Filter")
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


def load_people() -> list[dict]:
    with open(DATA_FILE, newline="") as f:
        return list(csv.DictReader(f))


def parse_int(value: Optional[str]) -> Optional[int]:
    try:
        return int(value) if value and value.strip() else None
    except ValueError:
        return None


def filter_people(
    people: list[dict],
    gender: Optional[str] = None,
    min_age: Optional[int] = None,
    max_age: Optional[int] = None,
    name: Optional[str] = None,
) -> list[dict]:
    result = []
    for row in people:
        if gender and row["Gender"] != gender:
            continue
        age = int(row["Age"])
        if min_age is not None and age < min_age:
            continue
        if max_age is not None and age > max_age:
            continue
        if name and name.lower() not in row["Name"].lower():
            continue
        result.append(row)
    return result


@app.get("/", response_class=HTMLResponse)
async def index(
    request: Request,
    gender: Optional[str] = None,
    min_age: Optional[str] = None,
    max_age: Optional[str] = None,
    name: Optional[str] = None,
):
    min_age_int = parse_int(min_age)
    max_age_int = parse_int(max_age)
    people = load_people()
    results = filter_people(people, gender=gender or None, min_age=min_age_int, max_age=max_age_int, name=name or None)
    return templates.TemplateResponse(request, "index.html", context={
        "results": results,
        "total": len(results),
        "total_all": len(people),
        "gender": gender or "",
        "min_age": min_age or "",
        "max_age": max_age or "",
        "name": name or "",
    })


@app.get("/api/people")
async def api_people(
    gender: Optional[str] = None,
    min_age: Optional[str] = None,
    max_age: Optional[str] = None,
    name: Optional[str] = None,
):
    people = load_people()
    results = filter_people(people, gender=gender or None, min_age=parse_int(min_age), max_age=parse_int(max_age), name=name or None)
    return {"count": len(results), "results": results}
