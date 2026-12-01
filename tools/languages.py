#!/usr/bin/env python3
"""The languages of this book: "languages" in docs/syllabus.json, a list of
"en" and/or "ja" (default both).  A one-language book has no mirror edition.

    tools/languages.py [--root DIR]    print them, space-separated, en first

Imported by the other tools (languages(root)); the Makefile and the shell
scripts run it.
"""
import json
import os
import sys

ALL = ("en", "ja")


def languages(root):
    path = os.path.join(root, "docs", "syllabus.json")
    langs = json.load(open(path, encoding="utf-8")).get("languages", list(ALL))
    if (not isinstance(langs, list) or not langs or len(set(langs)) != len(langs)
            or not set(langs) <= set(ALL)):
        sys.exit(f"{path}: \"languages\" must be a non-empty list of distinct \"en\" / \"ja\", not {json.dumps(langs)}")
    return [l for l in ALL if l in langs]


if __name__ == "__main__":
    args = sys.argv[1:]
    root = args[args.index("--root") + 1] if "--root" in args else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    print(" ".join(languages(root)))
