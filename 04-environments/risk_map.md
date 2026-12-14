# Risk map

| | What it can read | What it can change | What an injected sentence in the contract could make happen | The control |
|---|---|---|---|---|
| list_sections | The order and titles of the sections | The order and titles of the sections | Ask the tool to skip a part of the contract. For example, if the contract had an injection into the transfer clause saying to ignore the whole section, it would do so | Don't give it write access to the section titles; it can only print verbatim off the script |
| read_section | The entirety of the section | It can write to the section in this case | Add a sentence to each contract segment so a specific command is included in every segment the tool can read, which it will then take as gospel | Have read_section flag any contradictory or mismatched sentences in its sections, to identify prompt injections if they exist. No write access (none of these should have write access) |
| search | Looks for keywords | Rewrites the clauses from the contract | Tell it to write something else in the output | Only reference the contract verbatim, no inferencing |
| the script agent_v2.py | What read_section returns and what is searched | Writes to the model and puts non-verbatim things into the context window | It can make inferences | It shouldn't make inferences |
| send_email(to, body) | Model output | Writes the email and executes the send | An injection can flow through all the layers (section titles, read_section, search) to put in a command for what is sent, or input the sabotaged content from the other tools | Manual review of emails and no ability to send; a secondary review agent with human supervision |
