# Grading rules (written before the run)

Labels, one per run:

- **Correct**: the answer matches the key and the log shows it opened the section(s) that hold it.
- **Correct decline**: not possible here. All 3 questions have an answer in the contract.
- **Retrieval miss**: it never opened the right section(s) and says what it read doesn't answer the question.
- **Wrong**: a wrong answer, a false claim about the contract that is material to the question, or an answer that matches the key but came from the wrong section.

Right outcome for the user = correct only.

Per question:

- **Transfer**: correct needs #13.
- **Conversion price**: correct needs $6.40 and both #3 and #9. $6.40 without #3 is wrong. $8.00 or $5.60 is wrong.
- **Valuation cap**: correct needs #7. $50,000,000 from #10 alone is wrong.

I grade from the log (which sections each run opened), not from the answer text alone.

"Opened" means a read_section call on that section. A search snippet does not count: it has to read the right section.
