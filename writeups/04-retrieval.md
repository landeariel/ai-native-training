# 04: Retrieval

I wrote a script asking Haiku five questions about the SAFE, four answerable, under three setups: the whole contract (A), the right sections, 7, 9 and 13 (B), and wrong ones, 4, 10, 11 and 12 (C). I ran it twice, three times per question, 90 runs. The second time I removed the instruction to flag missing answers.

The model never invented an answer; I had predicted 12 inventions. In the second run A was right 15 of 15, B 12 and C 3, as I predicted. B used 22% of A's input tokens and lost only Q4, which also needs section 3. Of the 15 failures, 8 were retrieval misses (no answer) and 7 were wrong: false statements about the contract, one a full answer from the wrong section.

In the first run, 0 of 12 failed C answers opened by saying the contract lacked the clause; in the second, 5 of 12 did.

My misses: no answer key committed beforehand, the first run never graded, five questions on one contract, and obviously wrong sections in C.

Next I would give it a wrong section that looks right and see if it gets fooled.
