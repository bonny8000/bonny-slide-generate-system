#!/usr/bin/env python3
"""Check story links in a deck plan and optionally compare the ordered HTML slides.

Run before routing with just the plan, then again with the slide directory or
single HTML deck. --view produces Markdown for a separate editorial reading.
Only declared relationships are checked. Evidence quality and clarity need review.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from example_files import collect
from slide_html import document

ROLES = ("purpose", "structure", "evidence", "finding", "explain", "recommendation", "ask", "appendix")
SUPPORT = ("evidence", "finding")
SCAFFOLD = ("purpose", "structure", "appendix")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def fields(record, names, where):
    require(isinstance(record, dict), f"{where} must be an object")
    for name in names:
        require(text(record.get(name)), f"{where} needs {name}")


def records(record, name):
    rows = record.get(name)
    require(isinstance(rows, list) and rows, f"{name} must be a non-empty list")
    return rows


def validate(plan):
    require(isinstance(plan, dict), "plan must be an object")
    brief = plan.get("brief")
    fields(brief, ("outcome",), "brief")
    live = False
    for i, audience in enumerate(records(brief, "audiences"), 1):
        fields(audience, ("who", "need", "mode"), f"audience {i}")
        require(audience["mode"] in ("live", "read"), f"audience {i} needs mode live or read")
        live = live or audience["mode"] == "live"
    beats = brief.get("beats")
    require(isinstance(beats, dict) and beats and all(text(k) and text(v) for k, v in beats.items()),
            "brief.beats must map each key to a content goal")
    for optional in ("nonGoals", "stance", "visual"):
        if optional in brief:
            fields(brief, (optional,), "brief")
    assumptions = brief.get("assumptions", [])
    require(isinstance(assumptions, list) and all(map(text, assumptions)),
            "brief.assumptions must be a list of explicit assumptions")

    rows = records(plan, "slides")
    seen = {}
    covered = set()
    for i, row in enumerate(rows, 1):
        fields(row, ("id",), f"slide {i}")
        key = row["id"]
        require(key not in seen and not any(c.isspace() for c in key), f"duplicate or invalid id {key!r}")
        fields(row, ("title", "role", "beat", "screen"), key)
        role = row["role"]
        require(role in ROLES, f"{key} role must be one of {', '.join(ROLES)}")
        require(row["beat"] in beats, f"{key} has no matching content goal. Relink, move to backup or cut it")
        if role not in SCAFFOLD:
            covered.add(row["beat"])
        require("say" in row and (text(row["say"]) or row["say"] is None),
                f"{key} needs say (use null for a silent page)")
        if live and role not in ("structure", "appendix"):
            require(text(row["say"]), f"{key} needs a speaker cue for the live audience")
        refs = row.get("basedOn", [])
        require(isinstance(refs, list) and all(map(text, refs)), f"{key} basedOn must list slide IDs")
        for ref in refs:
            require(seen.get(ref) in SUPPORT, f"{key} needs earlier evidence or a finding for {ref}")
        if role == "evidence" or (role == "finding" and not refs):
            require(text(row.get("source")), f"{key} needs a source for the evidence shown here")
        if role == "recommendation":
            if len(rows) == 1:
                require(text(row.get("source")), f"{key} needs a source for the visible grounds")
            else:
                require(refs, f"{key} needs basedOn pointing to earlier evidence or a finding")
        seen[key] = role

    missing = sorted(beats.keys() - covered)
    require(not missing, f"content goals missing from the main story: {', '.join(missing)}")
    for i, item in enumerate(records(brief, "success"), 1):
        fields(item, ("check", "at"), f"success check {i}")
        key = item["at"]
        require(key in seen and seen[key] not in SCAFFOLD,
                f"success check {i} needs a substantive main slide, got {key!r}")


def compact(value):
    return "".join(value.split())


def check_html(rows, deck):
    actual = []
    for path in collect([deck]):
        root = document(path.read_text(encoding="utf-8"))
        nodes = [node for node in root.walk(visible=True) if "slide" in node.classes]
        require(nodes, f"{path} has no visible slides")
        actual.extend(nodes)
    ids = [node.attrs.get("id") for node in actual]
    expected = [row["id"] for row in rows]
    require(ids == expected, f"slide IDs or order differ. Expected {expected}, found {ids}")
    for row, node in zip(rows, actual):
        elements = list(node.walk(visible=True))
        marked = [el for el in elements if "data-story-title" in el.attrs]
        headings = marked or [el for el in elements if el.tag == "h1"]
        title = compact(row["title"])
        matches = (any(title == compact(el.text()) for el in headings)
                   if headings else title in compact(node.text()))
        require(matches, f"{row['id']} title changed or missing. Reconcile the plan and review the story again")


def cell(value):
    return " ".join((value or "—").split()).replace("|", r"\|")


def review(plan, view):
    """Give the reader only the information the selected pass may use."""
    brief = plan["brief"]
    if view == "map":
        print(f"**簡報目標**　{brief['outcome']}")
        for audience in brief["audiences"]:
            mode = "現場" if audience["mode"] == "live" else "自讀"
            print(f"- {audience['who']}（{mode}）　{audience['need']}")
        for name, label in (("nonGoals", "範圍限制"), ("stance", "立場"), ("visual", "視覺")):
            if name in brief:
                print(f"- {label}　{brief[name]}")
        print("\n**成功標準**")
        for item in brief["success"]:
            print(f"- {item['check']}（{item['at']}）")
        if brief.get("assumptions"):
            print("\n**待確認假設**")
            for note in brief["assumptions"]:
                print(f"- {note}")
        print("\n| 頁 | 標題 | 內容目標 | 畫面 | 口頭 |")
        print("|---|---|---|---|---|")
    for i, row in enumerate(plan["slides"], 1):
        if view == "titles":
            print(f"{i}. {row['title']}")
        elif view == "reader":
            print(f"### {i}. {row['title']}\n\n{row['screen']}\n")
        elif view == "map":
            values = (row["id"], row["title"], brief["beats"][row["beat"]], row["screen"], row["say"])
            print("| " + " | ".join(map(cell, values)) + " |")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("deck", type=Path, nargs="?", help="HTML deck or ordered slide directory")
    parser.add_argument("--view", choices=("titles", "map", "reader"))
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        validate(plan)
        if args.deck:
            check_html(plan["slides"], args.deck)
    except (OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if args.view:
        review(plan, args.view)
    else:
        checked = "story links" + (", HTML order and titles" if args.deck else "")
        print(f"PASS: {len(plan['slides'])} slides checked for {checked}. Editorial review still required.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
