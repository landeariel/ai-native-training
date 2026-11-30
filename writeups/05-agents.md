# Module 3 day 1: an agent with three tools

I gave Haiku three tools over the 22 sections and asked 3 questions 3 times, against a whole-contract call that scored 15 of 15 at $0.0016 a question.

Under the rules I committed before the run, 1 of 9 were correct; counting what the customer was told, 6 of 9.

Cost averaged 0.48× the whole-contract call, from 0.13× to 0.94× by question, and the one fully correct conversion answer cost 1.57×.

There were 8 failures. 5 of them traced to the search tool showing two numbers on every row, for the script's derived segment number and the contract's number. The model grabbed the contract number instead of the script-derived segment. So the read_section tool opened the correct section it was asked to do so, but the model asked for the wrong sections. This is something I would need to fix for next time via being specific around one number per row. The other 3 failures were because the model answered from a snippet and did not open the sections needed.

This doesn't show that agentic searching off a split document fails, only that this agent with these tools and these instructions fail. This is only on 3 questions and one contract. As for changes, the first change I'd make is one number per row in the search output, then rerun the same 9 with the same rules.
