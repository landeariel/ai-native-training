"""
Module 2, experiment 2: split the SAFE contract into sections by heading.

No model calls. Prints each section's number, name and word count, and checks that
the sections add up to the whole contract.

    01-tokens/.venv/bin/python 02-context/split_sections.py

Other scripts can import split_sections() to get the text of chosen sections,
so no copy of the contract text is saved here (the contract folder is gitignored).
"""

import re
from pathlib import Path

CONTRACT = Path(__file__).parent.parent / "01-tokens" / "contract" / "contract_clean.txt"

# (section name, pattern that matches the heading line), in the order they appear.
# Each section runs from its heading to the line before the next heading.
HEADINGS = [
    ("Cover legend and opening", r"^EX1A-6"),
    ("Recitals", r"^RECITALS$"),
    ("Agreement opening (Offering Price, Discount Rate)", r"^AGREEMENT$"),
    ("1(a) Events: Equity Financing", r"^1\.\s+Events\.$"),
    ("1(b) Events: Liquidity Event", r"^\(b\)\s+Liquidity Event\."),
    ("1(c) Events: Dissolution Event", r"^\(c\)\s+Dissolution Event\."),
    ("1(d) Events: Forced Conversion Event", r"^\(d\)\s+Forced Conversion Event\."),
    ("1(e) Events: Termination", r"^\(e\)\s+Termination\."),
    ("2 Definitions", r"^2\.\s+Definitions\."),
    ("3 Issuance of Conversion Shares", r"^3\.\s+Issuance of Conversion Shares\."),
    ("4 Company Representations", r"^4\.\s+Company Representations\."),
    ("5 Investor Representations", r"^5\.\s+Investor Representations\."),
    ("6 Miscellaneous", r"^6\.\s+Miscellaneous\."),
    ("Signature page", r"^IN WITNESS WHEREOF"),
    ("Annex A: Investor Certification (intro)", r"^ANNEX A$"),
    ("Annex A: For all investors", r"^FOR ALL INVESTORS$"),
    ("Annex A: Individual accredited investors", r"^FOR ALL INDIVIDUAL ACCREDITED INVESTORS ONLY:"),
    ("Annex A: Non-individual accredited investors", r"^FOR ALL NON-INDIVIDUAL ACCREDITED INVESTORS"),
    ("Annex A: Non-U.S. person investors", r"^FOR ALL NON-U\.S\. PERSON INVESTORS"),
    ("Annex A: Signature lines", r"^FOR ALL INDIVIDUAL INVESTORS:"),
    ("Anti-money laundering requirements", r"^ANTI MONEY LAUNDERING REQUIREMENTS$"),
    ("Anti-money laundering information form", r"^ANTI-MONEY LAUNDERING INFORMATION FORM$"),
]


def split_sections():
    """Return a list of {"number", "name", "text", "words"} covering the whole contract."""
    lines = CONTRACT.read_text().splitlines()
    starts, search_from = [], 0
    for name, pattern in HEADINGS:
        for i in range(search_from, len(lines)):
            if re.search(pattern, lines[i].strip()):
                starts.append(i)
                search_from = i + 1
                break
        else:
            raise SystemExit(f"Heading not found: {name}")
    sections = []
    for n, ((name, _), start) in enumerate(zip(HEADINGS, starts), 1):
        end = starts[n] if n < len(starts) else len(lines)
        text = "\n".join(lines[start:end]).strip()
        sections.append({"number": n, "name": name, "text": text, "words": len(text.split())})
    return sections


if __name__ == "__main__":
    sections = split_sections()
    print(f"{'#':>2}  {'Section':<52} {'Words':>6}")
    for s in sections:
        print(f"{s['number']:>2}  {s['name']:<52} {s['words']:>6,}")
    total = sum(s["words"] for s in sections)
    whole = len(CONTRACT.read_text().split())
    print(f"    {'Total':<52} {total:>6,}")
    print(f"    {'Whole contract (check)':<52} {whole:>6,}")
