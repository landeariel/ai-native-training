"""
Module 3, v2: three tools over the 22 SAFE sections from 02-context/split_sections.py.

v2 changes only how sections are displayed: each row and header shows the splitter's number and
the heading without the contract's own section number. Everything else is the same as tools.py.

    list_sections()      -> every section's number, heading and word count
    read_section(n)      -> the full text of section n
    search(keyword)      -> section numbers containing the keyword, each with a one-line snippet

No model calls here. Run this file on its own to try the tools offline:

    01-tokens/.venv/bin/python 03-agents/tools.py
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "02-context"))
from split_sections import split_sections  # noqa: E402

SECTIONS = {s["number"]: s for s in split_sections()}
# v2: headings shown without the contract's own section number ("6 Miscellaneous" -> "Miscellaneous",
# "1(d) Events: Forced Conversion Event" -> "Events: Forced Conversion Event"), so each row has one number.
HEADINGS = {n: re.sub(r"^\d+(\([a-z]\))?\s+", "", s["name"]) for n, s in SECTIONS.items()}
SNIPPET_CHARS = 80   # characters of context on each side of the first match

# Tool definitions sent to the model: name, description, and the shape of the input.
TOOL_DEFINITIONS = [
    {
        "name": "list_sections",
        "description": "List every section of the contract with its number, heading and word count.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {
        "name": "read_section",
        "description": "Return the full text of one contract section, by its number from list_sections.",
        "input_schema": {
            "type": "object",
            "properties": {"n": {"type": "integer", "description": "Section number (1-22)."}},
            "required": ["n"],
        },
    },
    {
        "name": "search",
        "description": ("Find the sections whose text contains a keyword (case-insensitive). Returns each "
                        "matching section number with a one-line snippet around the first match."),
        "input_schema": {
            "type": "object",
            "properties": {"keyword": {"type": "string", "description": "Word or phrase to look for."}},
            "required": ["keyword"],
        },
    },
]


def list_sections():
    return "\n".join(f"{n}. {HEADINGS[n]} ({s['words']:,} words)" for n, s in SECTIONS.items())


def read_section(n):
    if n not in SECTIONS:
        raise ValueError(f"No section {n}. Sections run from 1 to {len(SECTIONS)}.")
    s = SECTIONS[n]
    return f"Section {n}: {HEADINGS[n]}\n\n{s['text']}"


def search(keyword):
    keyword = keyword.strip()
    if not keyword:
        raise ValueError("Keyword is empty.")
    hits = []
    for n, s in SECTIONS.items():
        m = re.search(re.escape(keyword), s["text"], re.I)
        if m:
            start, end = max(0, m.start() - SNIPPET_CHARS), m.end() + SNIPPET_CHARS
            snippet = " ".join(s["text"][start:end].split())
            hits.append(f"{n}. {HEADINGS[n]}: ...{snippet}...")
    return "\n".join(hits) if hits else f"No section contains '{keyword}'."


def run_tool(name, args):
    """Run one tool call from the model. Returns (result text, is_error)."""
    try:
        if name == "list_sections":
            return list_sections(), False
        if name == "read_section":
            return read_section(int(args["n"])), False
        if name == "search":
            return search(str(args["keyword"])), False
        return f"Unknown tool: {name}", True
    except (KeyError, ValueError, TypeError) as e:
        return f"Error: {e}", True


if __name__ == "__main__":
    print("=== list_sections ===")
    print(list_sections())
    print("\n=== search('jury') ===")
    print(search("jury"))
    print("\n=== read_section(7), first 300 characters ===")
    print(read_section(7)[:300])
    print("\n=== bad calls ===")
    print(run_tool("read_section", {"n": 99}))
    print(run_tool("search", {"keyword": "zebra"}))
