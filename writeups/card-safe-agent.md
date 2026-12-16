# Card: the SAFE question-answering agent (modules 3 and 4)

Five lines to have in front of me when I describe this build. One contract (16,289 tokens), Haiku. The agent ran 3 questions 3 times each; the baseline ran 5 questions 3 times each in the retrieval build, so the question sets are not identical.

- Baseline (whole contract, one call): 15 of 15 on its 5 questions, $0.0016 a question
- Agent, my committed rules: 1 of 9, then 5 of 9 after the fix
- Agent, what the customer was told: 6 of 9, then 8 of 9
- Agent cost: about half the baseline (0.48x, then 0.52x)
- Still broken: 4 runs answer from a snippet, 6 of 9 cite the wrong section number

Bottom line: the agent cost half as much and lost on quality, so at this size I'd send the whole contract. An agent earns its place when the document is too big for that.
