"""Author bilingual procedure records; generated Markdown is also editable."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def pair(fr, en):
    return {"fr": fr, "en": en}


def task(key, title, role, frequency, goal, before, steps, result, trouble, covers=(), fields=()):
    return dict(id=key, title=pair(*title), role=pair(*role), frequency=frequency,
                goal=pair(*goal), before=pair(*before), steps=[pair(*s) for s in steps],
                result=pair(*result), trouble=pair(*trouble), covers=list(covers), fields=list(fields))


def write(name, tasks):
    (HERE / (name + ".json")).write_text(json.dumps(tasks, ensure_ascii=False, indent=2) + "\n")
