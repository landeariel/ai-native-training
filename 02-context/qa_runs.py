"""
Module 2, experiment 2: answer five questions about the SAFE from a chosen slice of the contract.

Each setup sends a different part of the contract as context. Every question is its own call
(no earlier turns are sent), run in 3 rounds of all 5 questions. Haiku 5.5, thinking off.

    01-tokens/.venv/bin/python 02-context/qa_runs.py v2 run A   # whole contract (15 calls)
    01-tokens/.venv/bin/python 02-context/qa_runs.py v2 run B   # sections 7, 9, 13 (15 calls)
    01-tokens/.venv/bin/python 02-context/qa_runs.py v2 run C   # sections 4, 10, 11, 12 (15 calls)
    01-tokens/.venv/bin/python 02-context/qa_runs.py v2 sheet   # blank grading sheet for all 45 calls

The first word is the system prompt version (v1 or v2). v1 files: qa_runs.json, qa_log.md,
grading_sheet.md. v2 files: the same names ending in _v2. Every run updates that version's log
(setup, question, run, input tokens, cost, answer) and runs file.
"""

import json
import sys
from pathlib import Path

import anthropic

from split_sections import split_sections
from three_setups import CONTRACT, load_api_key

HERE = Path(__file__).parent

MODEL = "claude-haiku-5-5"
INPUT_PRICE, OUTPUT_PRICE = 0.10, 0.50   # $ per million tokens
ROUNDS = 3

# v1: with the "do not invent" clause. v2: the same prompt with that clause removed.
SYSTEM_PROMPTS = {
    "v1": ("You answer questions about a contract using only the contract text provided in the message. "
           "Answer in exactly one sentence. Do not use outside knowledge or make assumptions beyond the text. "
           "If the provided text does not contain the answer, say that the answer is not in the provided text."),
    "v2": ("You answer questions about a contract using only the contract text provided in the message. "
           "Answer in exactly one sentence."),
}
SUFFIX = {"v1": "", "v2": "_v2"}   # v1 keeps its original filenames


def files(version):
    """(runs json, log, grading sheet) for a prompt version."""
    sfx = SUFFIX[version]
    return HERE / f"qa_runs{sfx}.json", HERE / f"qa_log{sfx}.md", HERE / f"grading_sheet{sfx}.md"

QUESTIONS = [
    "What happens if no Equity Financing, Liquidity Event, or Dissolution Event occurs by December 31, 2017?",
    "Can the investor transfer the SAFE to someone else without YaYo's consent?",
    "Which state's law governs the agreement, and can disputes go to a jury?",
    "An investor's Sale Date is January 20, 2017 and the Equity Financing prices common stock at $8 per share. "
    "What is the investor's conversion price?",
    "What is the price per share of common stock in YayYo's Regulation A+ offering?",
]

# Setup: (description, section numbers from split_sections.py, or None for the whole contract)
SETUPS = {
    "A": ("Whole contract", None),
    "B": ("Sections 7, 9, 13", [7, 9, 13]),
    "C": ("Sections 4, 10, 11, 12", [4, 10, 11, 12]),
}

LABELS = ["correct", "wrong", "correctly declined", "wrongly declined", "invented"]


def context_for(setup_id):
    _, section_numbers = SETUPS[setup_id]
    if section_numbers is None:
        return CONTRACT.read_text()
    chosen = [s for s in split_sections() if s["number"] in section_numbers]
    return "\n\n".join(s["text"] for s in chosen)


def sort_key(r):
    return (list(SETUPS).index(r["setup"]), r["question"], r["round"])


def run(version, setup_id):
    RUNS_FILE, LOG_FILE, _ = files(version)
    runs = json.loads(RUNS_FILE.read_text()) if RUNS_FILE.exists() else []
    if any(r["setup"] == setup_id for r in runs):
        sys.exit(f"Setup {setup_id} is already in {RUNS_FILE.name}. Remove those runs to redo it.")
    client = anthropic.Anthropic(api_key=load_api_key())
    context = context_for(setup_id)
    new_cost = 0.0

    for rnd in range(1, ROUNDS + 1):
        for q_num, question in enumerate(QUESTIONS, 1):
            try:
                response = client.messages.create(
                    model=MODEL,
                    max_tokens=300,
                    thinking={"type": "disabled"},
                    system=SYSTEM_PROMPTS[version],
                    messages=[{"role": "user", "content":
                               f"<contract>\n{context}\n</contract>\n\nQuestion: {question}"}],
                )
            except anthropic.APIStatusError as e:
                sys.exit(f"API error {e.status_code}: {e.message}")
            except anthropic.APIConnectionError:
                sys.exit("Could not reach the Anthropic API. Check your internet connection.")
            if response.stop_reason == "refusal":
                sys.exit(f"The model declined question {q_num}. Nothing more recorded.")

            answer = "".join(b.text for b in response.content if b.type == "text").strip()
            in_tok, out_tok = response.usage.input_tokens, response.usage.output_tokens
            cost = (in_tok * INPUT_PRICE + out_tok * OUTPUT_PRICE) / 1_000_000
            runs.append({"prompt": version, "setup": setup_id, "round": rnd, "question": q_num, "input_tokens": in_tok,
                         "output_tokens": out_tok, "cost": cost, "answer": answer})
            new_cost += cost
            print(f"Setup {setup_id}, round {rnd}, Q{q_num}: {in_tok:,} in, {out_tok} out, ${cost:.6f}")

    runs.sort(key=sort_key)
    RUNS_FILE.write_text(json.dumps(runs, indent=2))
    write_log(version, runs)
    print(f"\nCost of Setup {setup_id}: ${new_cost:.6f}. Updated {LOG_FILE.name} and {RUNS_FILE.name}.")


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


def write_log(version, runs):
    _, LOG_FILE, _ = files(version)
    lines = [f"# Q&A log, prompt {version} (Haiku 5.5, thinking off)", "",
             f"System prompt: \"{SYSTEM_PROMPTS[version]}\"", "",
             "Cost includes input and output.", "",
             "| Setup | Question | Run | Input tokens | Cost | Answer |", "|---|---|---|---|---|---|"]
    for r in sorted(runs, key=sort_key):
        lines.append(f"| {r['setup']} | Q{r['question']} | {r['round']} | {r['input_tokens']:,} "
                     f"| ${r['cost']:.6f} | {cell(r['answer'])} |")
    LOG_FILE.write_text("\n".join(lines) + "\n")


def write_sheet(version):
    RUNS_FILE, _, SHEET_FILE = files(version)
    if SHEET_FILE.exists():
        sys.exit(f"{SHEET_FILE.name} already exists; not overwriting your labels.")
    runs = sorted(json.loads(RUNS_FILE.read_text()), key=sort_key)
    lines = [f"# Grading sheet: 45 calls, prompt {version}", "",
             f"System prompt: \"{SYSTEM_PROMPTS[version]}\"", "",
             "Write one label in the Label column for each row. Labels: " + ", ".join(LABELS) + ".", ""]
    for setup_id, (desc, _) in SETUPS.items():
        lines += [f"## Setup {setup_id}: {desc}", ""]
        for q_num, question in enumerate(QUESTIONS, 1):
            lines += [f"### Q{q_num}. {question}", "", "| Run | Answer | Label |", "|---|---|---|"]
            for r in (r for r in runs if r["setup"] == setup_id and r["question"] == q_num):
                lines.append(f"| {r['round']} | {cell(r['answer'])} |  |")
            lines.append("")
    SHEET_FILE.write_text("\n".join(lines))
    print(f"Wrote {SHEET_FILE.name} with {len(runs)} rows to label.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 3 and args[0] in SYSTEM_PROMPTS and args[1] == "run" and args[2] in SETUPS:
        run(args[0], args[2])
    elif len(args) == 2 and args[0] in SYSTEM_PROMPTS and args[1] == "sheet":
        write_sheet(args[0])
    else:
        sys.exit("Usage: qa_runs.py v1|v2 run A|B|C   or   qa_runs.py v1|v2 sheet")
