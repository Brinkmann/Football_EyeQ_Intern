"""Prepare local, single-message review tasks. No model calls or network access."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
DRAFTS = HERE.parents[1] / "02 Self-Check vs Independent Review/01 Draft Drills"
RUBRIC = HERE.parent / "01 Review Standards/Drill Review Rubric v0.2.md"
PROMPT = HERE / "Common Prompt.md"
KEY = HERE / "Ground Truth.md"
PROTOCOL = HERE / "Test Protocol.md"
SCORING = HERE / "Results/README.md"
DRILLS = [DRAFTS / f"PC-{n}.md" for n in range(101, 111)]
TARGETS = {
    "PC-102": ["PC-102"], "PC-103": ["PC-103"], "PC-104": ["PC-104"],
    "PC-107": ["PC-107"], "PC-108": ["PC-108"],
    "PC-109": ["PC-109a", "PC-109b"], "PC-110": ["PC-110a", "PC-110b", "PC-110c"],
}
CONDITIONS = ["Without Criteria", "With Criteria"]


def digest(data):
    return sha256(data).hexdigest()


def criteria():
    text = RUBRIC.read_text(encoding="utf-8")
    block = text[text.index("## Coaching criteria"):text.index("## Publication criteria")].strip()
    if re.findall(r"^\| ([A-D]\d) ·", block, re.M) != "A1 A2 A3 B1 B2 B3 C1 C2 C4 C5".split():
        raise ValueError("Check the ten coaching criteria before preparing the study")
    return block.encode() + b"\n\n"


def snapshot():
    return "".join(f"{digest(p.read_bytes())}  {p.name}\n"
                   for p in [*DRILLS, PROMPT, RUBRIC, KEY, PROTOCOL, SCORING, Path(__file__).resolve()])


def write_csv(path, header, rows):
    with path.open("x", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        writer.writerows(rows)


def prepare(destination):
    frozen = (HERE / "Inputs.sha256").read_text(encoding="utf-8")
    if snapshot() != frozen:
        raise ValueError("Study inputs differ from Inputs.sha256. Check changes before a new run.")
    common = PROMPT.read_bytes().rstrip() + b"\n\n"
    extra = criteria()
    # Use the same mixed order in each block. Independent report codes conceal
    # the condition from the person matching findings to the coach's key.
    order = sorted(DRILLS, key=lambda p: digest(("v1/" + p.stem).encode()))
    tasks = []
    for condition in CONDITIONS:
        for drill in order:
            code = "R" + digest((condition + drill.stem).encode())[:6].upper()
            name = f"{len(tasks)+1:02}-{code}.txt"
            body = common + (extra if condition == CONDITIONS[1] else b"")
            body += b"## Submitted drill\n\n" + drill.read_bytes()
            if any(token in body.lower() for token in (
                b"pc-1", b"ground truth", b"easy set", b"oliver", b"file://", b"../",
            )):
                raise ValueError(f"Check the contents of {name} for identifying material")
            tasks.append((condition, code, drill.stem, name, body))
    if len({row[1] for row in tasks}) != len(tasks):
        raise ValueError("Duplicate report code")

    destination.mkdir(parents=True, exist_ok=False)
    for folder in [*CONDITIONS, "Reports", "Scoring", "Operator"]:
        (destination / folder).mkdir()
    manifest, sessions, decisions, matches = [], [], [], []
    index = ["# First reports · operator checklist", "",
             "Use the same model and settings throughout. Record them in `Operator/Sessions.csv`.",
             "Open a fresh isolated chat for each row and paste only the full text of that task.",
             "Save its first response verbatim in Reports using the filename shown. Log any deviation.",
             "Keep this checklist and the rest of the run folder out of the chat.", "",
             "| Order | Open one task | Save first response as |", "| --- | --- | --- |"]
    for serial, (condition, code, drill, name, body) in enumerate(tasks, start=1):
        (destination / condition / name).write_bytes(body)
        index.append(f"| {serial} | [{name}](<{condition}/{name}>) | `Reports/{code}.md` |")
        manifest.append([name, condition, code, drill, digest(body)])
        sessions.append([name, code, "", "", "", "", "", "", ""])
        decisions.append([code, drill, "", "", "", ""])
        for target in TARGETS.get(drill, []):
            matches.append([code, target, "", "", "", ""])

    ops, scoring = destination / "Operator", destination / "Scoring"
    (destination / "Start here.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    (ops / "Inputs.sha256").write_text(frozen, encoding="utf-8")
    write_csv(ops / "Manifest.csv", ["Task", "Condition", "Report", "Drill", "Task SHA256"], manifest)
    write_csv(ops / "Sessions.csv", ["Task", "Report", "Date UTC", "Tool", "Model version",
                                    "Settings and budget", "Session reference", "Minutes", "Deviation"], sessions)
    write_csv(scoring / "Decisions.csv", ["Report", "Drill", "Verdict", "Unsupported block",
                                         "Other findings", "Evidence or follow-up"], sorted(decisions))
    write_csv(scoring / "Matches.csv", ["Report", "Target", "Match", "Report evidence",
                                       "Repair", "Reason or risk"], sorted(matches))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", help="A new local run name such as pilot-01")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", args.run):
        parser.error("Use letters, numbers, underscores or hyphens for the run name")
    output = HERE / "Local runs" / args.run
    if output.exists():
        parser.error("Run already exists. Choose a new name to preserve existing reports.")
    prepare(output)
    print(output / "Start here.md")
