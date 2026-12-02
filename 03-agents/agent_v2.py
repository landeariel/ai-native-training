"""
Module 3, v2: the same agent as agent.py, using tools_v2.py (one number per section row).

The model starts with no contract text. Each turn it either calls tools
(list_sections, read_section, search) or gives its final answer. Every question
gets a fresh conversation, at most MAX_TURNS model calls. Haiku 5.5, thinking off,
same settings as 02-context/qa_runs.py.

    01-tokens/.venv/bin/python 03-agents/agent_v2.py run  # 3 questions x 3 runs (calls the API)

Every model call is logged to agent_log_v2.md and agent_runs_v2.json:
question, run, turn, tool name, arguments, result size, input and output tokens.
No grading happens here.
"""

import json
import sys
from pathlib import Path

import anthropic

from tools_v2 import TOOL_DEFINITIONS, run_tool

sys.path.insert(0, str(Path(__file__).parent.parent / "02-context"))
from three_setups import load_api_key  # noqa: E402

HERE = Path(__file__).parent
RUNS_FILE = HERE / "agent_runs_v2.json"
LOG_FILE = HERE / "agent_log_v2.md"

# Same settings as 02-context/qa_runs.py
MODEL = "claude-haiku-5-5"
INPUT_PRICE, OUTPUT_PRICE = 0.10, 0.50   # $ per million tokens
MAX_TOKENS = 300
THINKING = {"type": "disabled"}

MAX_TURNS = 10
RUNS = 3

# The v2 prompt from qa_runs.py, with "provided in the message" changed to "you retrieve with
# the tools", since the agent starts with no contract text.
SYSTEM_PROMPT = ("You answer questions about a contract using only the contract text you retrieve "
                 "with the tools. Answer in exactly one sentence.")

# From 03-agents/prerun.md, word for word.
QUESTIONS = [
    "Can the investor transfer the SAFE to someone else without YayYo's consent?",
    "An investor's Sale Date is January 20, 2017 and the Equity Financing prices common stock at $8 per share. "
    "What is the investor's conversion price?",
    "What is the valuation cap on the SAFE, in dollars?",
]


def ask(client, question):
    """One fresh conversation for one question. Returns (final answer, list of per-call log rows)."""
    messages = [{"role": "user", "content": question}]
    calls = []
    for turn in range(1, MAX_TURNS + 1):
        try:
            response = client.messages.create(
                model=MODEL, max_tokens=MAX_TOKENS, thinking=THINKING,
                system=SYSTEM_PROMPT, tools=TOOL_DEFINITIONS, messages=messages,
            )
        except anthropic.APIStatusError as e:
            sys.exit(f"API error {e.status_code}: {e.message}")
        except anthropic.APIConnectionError:
            sys.exit("Could not reach the Anthropic API. Check your internet connection.")

        in_tok, out_tok = response.usage.input_tokens, response.usage.output_tokens
        row = {"turn": turn, "input_tokens": in_tok, "output_tokens": out_tok,
               "cost": (in_tok * INPUT_PRICE + out_tok * OUTPUT_PRICE) / 1_000_000,
               "stop_reason": response.stop_reason, "tools": []}
        calls.append(row)

        if response.stop_reason != "tool_use":
            text = "".join(b.text for b in response.content if b.type == "text").strip()
            if response.stop_reason == "end_turn":
                return text, calls
            return f"[stopped: {response.stop_reason}] {text}", calls

        # Run every tool the model asked for and send the results back.
        messages.append({"role": "assistant", "content": response.content})
        results = []
        for block in response.content:
            if block.type != "tool_use":
                continue
            result, is_error = run_tool(block.name, block.input)
            row["tools"].append({"name": block.name, "args": block.input, "result_chars": len(result),
                                 "result_words": len(result.split()), "error": is_error})
            results.append({"type": "tool_result", "tool_use_id": block.id,
                            "content": result, "is_error": is_error})
        messages.append({"role": "user", "content": results})

    return f"[no final answer within {MAX_TURNS} turns]", calls


def run():
    if not QUESTIONS:
        sys.exit("No questions yet. Add them to QUESTIONS (from prerun.md) before running.")
    if RUNS_FILE.exists():
        sys.exit(f"{RUNS_FILE.name} already exists. Move it aside to run again.")
    client = anthropic.Anthropic(api_key=load_api_key())
    records = []
    for rnd in range(1, RUNS + 1):
        for q_num, question in enumerate(QUESTIONS, 1):
            answer, calls = ask(client, question)
            records.append({"question": q_num, "run": rnd, "answer": answer, "calls": calls})
            cost = sum(c["cost"] for c in calls)
            print(f"Q{q_num}, run {rnd}: {len(calls)} model calls, ${cost:.6f}")
    records.sort(key=lambda r: (r["question"], r["run"]))
    RUNS_FILE.write_text(json.dumps(records, indent=2))
    write_log(records)
    print(f"\nTotal: ${sum(c['cost'] for r in records for c in r['calls']):.6f}. "
          f"Saved {LOG_FILE.name} and {RUNS_FILE.name}.")


def write_log(records):
    lines = ["# Agent log v2 (Haiku 5.5, thinking off, tools_v2)", "", f"System prompt: \"{SYSTEM_PROMPT}\"", "",
             f"Max {MAX_TURNS} model calls per question. One row per tool call; a model call with no "
             "tool call (the final answer) has an empty tool column. Result size is the tool's reply.", ""]
    for q_num, question in enumerate(QUESTIONS, 1):
        lines += [f"## Q{q_num}. {question}", ""]
        for r in (r for r in records if r["question"] == q_num):
            lines += [f"### Run {r['run']}", "",
                      "| Call | Tool | Arguments | Result size | Input tokens | Output tokens | Cost |",
                      "|---|---|---|---|---|---|---|"]
            for c in r["calls"]:
                tokens = f"{c['input_tokens']:,} | {c['output_tokens']:,} | ${c['cost']:.6f}"
                if not c["tools"]:
                    lines.append(f"| {c['turn']} | (answer) | | | {tokens} |")
                for i, t in enumerate(c["tools"]):
                    size = f"{t['result_words']:,} words ({t['result_chars']:,} chars)" + (" ERROR" if t["error"] else "")
                    shown = tokens if i == 0 else "(same call) | | "
                    lines.append(f"| {c['turn']} | {t['name']} | `{json.dumps(t['args'])}` | {size} | {shown} |")
            total_in = sum(c["input_tokens"] for c in r["calls"])
            total_out = sum(c["output_tokens"] for c in r["calls"])
            lines += ["", f"Totals: {len(r['calls'])} model calls, {total_in:,} input, {total_out:,} output, "
                      f"${sum(c['cost'] for c in r['calls']):.6f}", "",
                      f"**Answer:** {r['answer']}", ""]
    LOG_FILE.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    if sys.argv[1:] == ["run"]:
        run()
    else:
        sys.exit("Usage: agent_v2.py run")
