"""Fictional parcel inspection. No competition records or learned scores."""
from contextlib import closing
from pathlib import Path
import sqlite3


def history():
    query = Path(__file__).with_name("events.sql").read_text(encoding="utf-8")
    with closing(sqlite3.connect(":memory:")) as db:
        return db.execute(query).fetchall()


def review(priority, outcomes, slots):
    """Take a fixed budget with a deterministic alphabetical tie break."""
    if type(slots) is not int or not 0 <= slots <= len(outcomes):
        raise ValueError("Budget must fit the cohort")
    if priority.keys() != outcomes.keys() or not set(outcomes.values()) <= {0, 1}:
        raise ValueError("Expected matching keys and binary outcomes")
    selected = sorted(priority, key=lambda key: (-priority[key], key))[:slots]
    found = sum(outcomes[key] for key in selected)
    total = sum(outcomes.values())
    return {
        "selected": selected,
        "precision": found / slots if slots else None,
        "recall": found / total if total else None,
        "missed": total - found,
    }


if __name__ == "__main__":
    print("SYNTHETIC PARCEL EXERCISE ONLY")
    print(history())
    labels = {"birch": 1, "cedar": 0, "elm": 1, "pine": 0}
    for scores in ({"birch": 7, "cedar": 8, "elm": 5, "pine": 3},
                   {"birch": 9, "cedar": 2, "elm": 7, "pine": 2}):
        print(review(scores, labels, slots=2))
