#!/usr/bin/env python3
"""Extract, check and build Russian/Uzbek strings for an Android app.

Works on a resource folder already decoded with apktool. Never talks to a car.
"""
import argparse
import csv
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

LANGS = ("ru", "uz")
CJK = re.compile(r"[㐀-鿿]")
PLACEHOLDER = re.compile(r"%(?:\d+\$)?[-#+ 0,(]*\d*(?:\.\d+)?[a-zA-Z%]|\\n|\{\w+\}")
NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_.]*")


def find_source(res):
    for folder in ("values-zh-rCN", "values-zh", "values"):
        path = Path(res) / folder / "strings.xml"
        if path.is_file():
            return path
    sys.exit(f"no strings.xml found under {res}")


def read_source(res):
    """Return ({name: text} for Chinese strings, [names skipped for markup])."""
    strings, skipped = {}, []
    for node in ET.parse(find_source(res)).getroot().findall("string"):
        name = node.get("name")
        if node.get("translatable") == "false":
            continue
        if len(node):
            if CJK.search("".join(node.itertext())):
                skipped.append(name)
            continue
        text = node.text or ""
        if CJK.search(text):
            strings[name] = text
    return strings, skipped


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, fields, rows):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def extract(res, out, glossary):
    strings, skipped = read_source(res)
    terms = {r["zh"]: r for r in read_csv(glossary)} if glossary else {}
    rows = []
    for name, text in strings.items():
        hit = terms.get(text, {})
        rows.append({"name": name, "source": text,
                     "ru": hit.get("ru", ""), "uz": hit.get("uz", "")})
    write_csv(out, ["name", "source", "ru", "uz"], rows)
    filled = sum(1 for r in rows if r["ru"] and r["uz"])
    print(f"{len(rows)} strings written to {out}, {filled} filled from glossary")
    if skipped:
        print(f"skipped (contain markup, translate by hand): {', '.join(skipped)}")


def problems(res, translation):
    strings, _ = read_source(res)
    errors, warnings, seen = [], [], set()
    for row in read_csv(translation):
        name = row.get("name") or ""
        if not NAME.fullmatch(name):
            errors.append(f"{name!r}: invalid string name")
            continue
        if name in seen:
            errors.append(f"{name}: listed twice")
        seen.add(name)
        if name not in strings:
            errors.append(f"{name}: not in this app version")
            continue
        wanted = sorted(PLACEHOLDER.findall(strings[name]))
        for lang in LANGS:
            text = row.get(lang) or ""
            if not text:
                warnings.append(f"{name}: no {lang} translation")
            elif sorted(PLACEHOLDER.findall(text)) != wanted:
                errors.append(f"{name}: {lang} placeholders differ from source {wanted}")
    warnings += [f"{name}: missing from translation file" for name in strings if name not in seen]
    return errors, warnings


def check(res, translation):
    errors, warnings = problems(res, translation)
    for line in errors:
        print("ERROR", line)
    for line in warnings:
        print("warn ", line)
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


def android_escape(text):
    text = re.sub(r"(?<!\\)(['\"])", r"\\\1", text)
    if text[:1] in ("@", "?"):
        text = "\\" + text
    return escape(text)


def build(res, translation, out):
    if check(res, translation):
        sys.exit("fix the errors first")
    rows = read_csv(translation)
    for lang in LANGS:
        lines = [f'    <string name="{r["name"]}">{android_escape(r[lang])}</string>'
                 for r in rows if r.get(lang)]
        path = Path(out) / "res" / f"values-{lang}" / "strings.xml"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
                        + "\n".join(lines) + "\n</resources>\n", encoding="utf-8")
        print(f"{len(lines)} strings -> {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("extract", help="list Chinese strings in a CSV")
    p.add_argument("res")
    p.add_argument("out")
    p.add_argument("--glossary")
    p = sub.add_parser("check", help="validate a translation CSV")
    p.add_argument("res")
    p.add_argument("translation")
    p = sub.add_parser("build", help="write values-ru and values-uz")
    p.add_argument("res")
    p.add_argument("translation")
    p.add_argument("out")
    args = parser.parse_args()
    if args.command == "extract":
        extract(args.res, args.out, args.glossary)
    elif args.command == "check":
        sys.exit(check(args.res, args.translation))
    else:
        build(args.res, args.translation, args.out)


if __name__ == "__main__":
    main()
