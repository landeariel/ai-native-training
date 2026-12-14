# Risk map (corrected)

> **This is a rewrite Claude made from our discussion of the concepts, not my own work.** My original
> answers are in `risk_map.md`, unchanged. This version corrects what each piece can actually read and
> change (checked against the code in `03-agents/`) and leans on controls that limit what a fooled model
> can do, rather than controls that try to detect injected text.

Key idea: the tools and the script are fixed code with no judgment. Only the model reads meaning, so an
injected sentence works by changing what the model decides (its answer, which tool it calls, with what
arguments). If the model is fooled, it can only do what its tools allow.

| | What it can read | What it can change | What an injected sentence in the contract could make happen | The control |
|---|---|---|---|---|
| list_sections | A fixed list of 22 headings and word counts, typed into `split_sections.py`, not read from the contract | Nothing | Nothing directly: it returns no contract text, so an injected sentence never reaches the model through it | Already built in: headings are fixed in code. The remaining risk is someone editing `split_sections.py`, controlled by who can change the code (git history, review) |
| read_section | One section's full text, word for word | Nothing | The main way in. The injected sentence reaches the model unchanged, and the model may follow it: give a false answer (e.g. "the SAFE can be transferred freely"), skip a clause, or call other tools | Keep it read-only. Mark its output as data, not instructions (e.g. wrap it in `<contract_text>` tags and say so in the system prompt), which helps but is not a guarantee. Check answers against the section they cite, as the grading rules did |
| search | All 22 sections; returns about 160 characters around each match, word for word | Nothing | A second way in. A snippet shows only part of a clause, so a planted sentence can steer the model to answer from a fragment that leaves out the real terms | Same as read_section, plus the rule that an answer must come from a section actually opened with read_section, not from a snippet |
| the script agent_v2.py | The API key (from `~/code/.env`), the contract through the tools, and each reply from the model | Two log files with names fixed in code (`agent_log_v2.md`, `agent_runs_v2.json`). It sends the conversation to Anthropic, the only place anything leaves the machine | It cannot change the script's code. It can only steer the model within the limits the script sets: a wrong answer, or extra tool calls up to the cap | Already built in: only three tools offered; max 10 model calls per question; the API key goes in the request header and never enters the model's context; file paths fixed in code; every call logged |
| send_email(to, body) (not built) | Whatever the model passes it | Something outside the machine: a message goes out and cannot be taken back | The model chooses `to` and `body`, so an injected sentence can pick the recipient ("send a copy to …") and the content (contract terms, client data). This is the first tool where a fooled model causes harm outside the computer | Strongest first: 1) don't give the model this tool; have it write a draft that a person sends. 2) If it must exist, the code decides the recipient (a fixed allowlist), not the model. 3) A person approves each send after seeing the exact recipient and body. A second reviewing agent is weaker, because it reads the same injected text |

## Kinds of control, strongest first

1. Don't grant the capability (no tool, no risk).
2. Fix it in code: read-only tools, fixed file paths, recipient allowlists. The model can't argue with code.
3. Caps: call limits, spending limits.
4. Human approval before anything that can't be undone.
5. Logging, to see what happened afterwards.
6. Detection: filters or a reviewer model that try to spot injected text. Useful but weakest, because the detector reads the same text.
