"""Normalize common date formats to ISO YYYY-MM-DD."""
import sys
from datetime import datetime

FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%m/%d/%Y", "%d-%m-%Y", "%d.%m.%Y",
           "%b %d, %Y", "%B %d, %Y", "%d %b %Y", "%d %B %Y", "%Y/%m/%d"]

def normalize_date(value):
    value = " ".join(str(value).strip().split())
    for fmt in FORMATS:
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            continue
    raise ValueError(f"Unrecognized date format: {value!r}")

def normalize_many(values):
    ok, errors = {}, {}
    for v in values:
        try:
            ok[v] = normalize_date(v)
        except ValueError as exc:
            errors[v] = str(exc)
    return ok, errors

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "normalize":
        for raw in sys.argv[2:]:
            try:
                print(f"{raw} -> {normalize_date(raw)}")
            except ValueError as exc:
                print(exc)
    else:
        print('Usage: python date_tools.py normalize "26/12/2026"')
