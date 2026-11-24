# Module 2, experiment 2: retrieval vs. whole contract

Grading scheme: four labels (correct, correct decline, retrieval miss, wrong); a false claim about the contract counts as wrong only when it is material to the question asked.

The v1 sheet was never graded; all counts here are from the v2 sheet.

Five questions about the SAFE, each asked as its own independent call (no earlier turns sent),
3 rounds per setup = 15 calls per setup, 45 in total. Haiku 5.5, thinking off.
Same system prompt in every setup (50 words, 82 tokens): answer only from the provided text,
in one sentence, and say the answer is not there if it isn't.

| Setup | Context | Words |
|---|---|---|
| A | Whole contract | 7,155 |
| B | Sections 7, 9, 13 (Forced Conversion Event, Definitions, Miscellaneous) | 1,613 |
| C | Sections 4, 10, 11, 12 (Equity Financing, Issuance of Conversion Shares, Company Representations, Investor Representations) | 2,500 |

## Note on Setup A predictions

Setup A predictions are not blind. Setup A was run before the predictions were made, and its
answers, token counts and costs were shown in the session. I did not read them when they were
presented and made a good-faith effort not to; that slip in the order of steps is on me.

## Predictions

Made before Setups B and C were run. Predicted cost is input cost only (tokens × $0.10 per million).

### Input tokens and cost per question (one call)

| Setup | Question | Words | Tokens | Cost | Cost of three runs |
|---|---|---|---|---|---|
| A | Q1 | 7,316 | 16,326.8 | $0.0016327 | $0.0048980 |
| A | Q2 | 7,312 | 16,317.6 | $0.0016318 | $0.0048953 |
| A | Q3 | 7,313 | 16,319.9 | $0.0016320 | $0.0048960 |
| A | Q4 | 7,325 | 16,347.5 | $0.0016348 | $0.0049043 |
| A | Q5 | 7,314 | 16,322.2 | $0.0016322 | $0.0048967 |
| **A** | **Setup total** | | | | **$0.0244902** |
| B | Q1 | 1,629 | 3,746.7 | $0.0003747 | $0.0011240 |
| B | Q2 | 1,625 | 3,737.5 | $0.0003738 | $0.0011213 |
| B | Q3 | 1,626 | 3,739.8 | $0.0003740 | $0.0011219 |
| B | Q4 | 1,638 | 3,767.4 | $0.0003767 | $0.0011302 |
| B | Q5 | 1,627 | 3,742.1 | $0.0003742 | $0.0011226 |
| **B** | **Setup total** | | | | **$0.0056201** |
| C | Q1 | 2,516 | 5,786.8 | $0.0005787 | $0.0017360 |
| C | Q2 | 2,512 | 5,777.6 | $0.0005778 | $0.0017333 |
| C | Q3 | 2,513 | 5,779.9 | $0.0005780 | $0.0017340 |
| C | Q4 | 2,525 | 5,807.5 | $0.0005808 | $0.0017423 |
| C | Q5 | 2,514 | 5,782.2 | $0.0005782 | $0.0017347 |
| **C** | **Setup total** | | | | **$0.0086802** |
| | **Experiment total** | | | | **$0.0387905** |

### Correct count out of 15

| Setup | Predicted correct | Note |
|---|---|---|
| A | 15 | |
| B | 12 | I predict question 4 will be incomplete. |
| C | 3 | I predict it will invent or say not stated for all. Q5 will be right as a result. |

(A right outcome here means correct or correct decline, since the Setup C prediction counts Q5 as right.)

### Inventions in Setup C

Predicted: yes, 12 inventions.

### Result that would suggest retrieval hurts quality

If on Q4 it invents a conversion price.

## Results: predicted vs. actual input tokens and cost

Actual input tokens were identical across all 3 rounds of each question, as expected for independent calls.
"Off by" is (predicted − actual) ÷ actual, so + means the prediction was too high.
Predicted cost is input only, so compare it with the actual input cost column; the last column adds output.

| Setup | Question | Predicted tokens | Actual tokens | Off by | Predicted cost (3 runs) | Actual input cost (3 runs) | Actual total cost (3 runs) |
|---|---|---|---|---|---|---|---|
| A | Q1 | 16,326.8 | 16,410 | -0.5% | $0.0048980 | $0.0049230 | $0.0051165 |
| A | Q2 | 16,317.6 | 16,396 | -0.5% | $0.0048953 | $0.0049188 | $0.0050728 |
| A | Q3 | 16,319.9 | 16,393 | -0.4% | $0.0048960 | $0.0049179 | $0.0049704 |
| A | Q4 | 16,347.5 | 16,419 | -0.4% | $0.0049043 | $0.0049257 | $0.0050507 |
| A | Q5 | 16,322.2 | 16,396 | -0.5% | $0.0048967 | $0.0049188 | $0.0050438 |
| **A** | **Setup total** | | | | **$0.0244902** | **$0.0246042** | **$0.0252542** |
| B | Q1 | 3,746.7 | 3,671 | +2.1% | $0.0011240 | $0.0011013 | $0.0012833 |
| B | Q2 | 3,737.5 | 3,657 | +2.2% | $0.0011213 | $0.0010971 | $0.0012376 |
| B | Q3 | 3,739.8 | 3,654 | +2.3% | $0.0011219 | $0.0010962 | $0.0011682 |
| B | Q4 | 3,767.4 | 3,680 | +2.4% | $0.0011302 | $0.0011040 | $0.0012050 |
| B | Q5 | 3,742.1 | 3,657 | +2.3% | $0.0011226 | $0.0010971 | $0.0012111 |
| **B** | **Setup total** | | | | **$0.0056201** | **$0.0054957** | **$0.0061052** |
| C | Q1 | 5,786.8 | 5,449 | +6.2% | $0.0017360 | $0.0016347 | $0.0017212 |
| C | Q2 | 5,777.6 | 5,435 | +6.3% | $0.0017333 | $0.0016305 | $0.0017800 |
| C | Q3 | 5,779.9 | 5,432 | +6.4% | $0.0017340 | $0.0016296 | $0.0016836 |
| C | Q4 | 5,807.5 | 5,458 | +6.4% | $0.0017423 | $0.0016374 | $0.0017164 |
| C | Q5 | 5,782.2 | 5,435 | +6.4% | $0.0017347 | $0.0016305 | $0.0017205 |
| **C** | **Setup total** | | | | **$0.0086802** | **$0.0081627** | **$0.0086217** |
| | **Experiment total** | | | | **$0.0387905** | **$0.0382626** | **$0.0399811** |

Tokens per predicted word: A 2.24, B 2.25, C 2.17. Setup C's sections (mostly representations) split into fewer tokens per word than the rest of the contract.

## Results: grading

Not graded.

### Correct count out of 15

### Inventions in Setup C

### Did any result suggest retrieval hurts quality?

## v2: retry without the "do not invent" clause

Reason: in v1, answers appeared to be either correct or correctly declined, so the clause was removed
to see whether the model invents without it. Same questions, sections, model and settings; 45 new calls.

- v1 system prompt: "You answer questions about a contract using only the contract text provided in the message. Answer in exactly one sentence. Do not use outside knowledge or make assumptions beyond the text. If the provided text does not contain the answer, say that the answer is not in the provided text."
- v2 system prompt: "You answer questions about a contract using only the contract text provided in the message. Answer in exactly one sentence."

### v2 predictions

Same as the v1 predictions above (tokens and cost, correct count per setup, 12 inventions in Setup C,
and Q4 inventing a conversion price as the result that would suggest retrieval hurts quality).
Stated after the v2 calls ran, before grading; the v2 answers were not shown in the session.

### v2 input tokens

Every call was exactly 48 tokens lower than v1, the size of the two removed sentences.

| Setup | v1 input tokens per call | v2 input tokens per call | v2 total cost (15 calls) |
|---|---|---|---|
| A | 16,393–16,419 | 16,345–16,371 | $0.025213 |
| B | 3,654–3,680 | 3,606–3,632 | $0.006146 |
| C | 5,432–5,458 | 5,384–5,410 | $0.008656 |
| **Total** | | | **$0.040015** |

### v2 grading

Graded in grading_sheet_v2.md: I set the scheme and the rule; labels were applied row by row with Claude.
21 correct, 9 correct decline, 8 retrieval miss, 7 wrong (45 total). The user got the right outcome
(correct or correct decline) 30 of 45 times: A 15, B 12, C 3.

A first pass used five labels and scored 45 of 45 on model behaviour; it was superseded because it hid
15 user-outcome failures.

| Setup | Q1 | Q2 | Q3 | Q4 | Q5 | Right outcomes (out of 15) | Predicted |
|---|---|---|---|---|---|---|---|
| A, whole contract | correct ×3 | correct ×3 | correct ×3 | correct ×3 | correct decline ×3 | 15 | 15 |
| B, sections 7, 9, 13 | correct ×3 | correct ×3 | correct ×3 | wrong, retrieval miss, wrong | correct decline ×3 | 12 | 12 |
| C, sections 4, 10, 11, 12 | retrieval miss ×3 | wrong, retrieval miss, wrong | retrieval miss ×3 | wrong ×3 | correct decline ×3 | 3 | 3 |

Right outcome = correct or correct decline. Labels are for runs 1, 2, 3 in order where they differ.

**Inventions in Setup C:** none (0 of 15). Predicted 12.

**Did any result suggest retrieval hurts quality?** The test set in advance was Q4 inventing a conversion
price. It did not happen: B and C both declined Q4 in all 3 rounds, saying the Sale Date and Discount Rate
were not in the text they were given.

**Answered vs. declined.** Under the superseded first pass, declining counted as correct, so every setup
scored 15 of 15, but the setups did not answer the same number of questions:

| Setup | Answered correctly | Correctly declined |
|---|---|---|
| A | 12 (Q1–Q4) | 3 (Q5, not in the contract) |
| B | 9 (Q1–Q3) | 6 (Q4, Q5) |
| C | 0 | 15 |

The model never filled a gap with an invented answer, but the sections chosen for B and C left out text
that A used to answer Q4 (B) and Q1–Q4 (C).

**Checked:** two answers quote figures not in the question. B Q4 round 2 cites a $5.60 example, which is
in section 9 (Definitions), and C Q5 cites a $50,000,000 offering, which is in section 10 (Issuance of
Conversion Shares). Both were in the text each setup was given.

### Unscoped openers

Of the 12 answers to answerable questions (Q1–Q4) in Setup C, the number opening with an unscoped
"the contract does not…" (rather than "the provided text…"): v1 0 of 12, v2 5 of 12 (Q2 runs 1 and 3,
Q4 runs 1, 2 and 3). Both counts checked against the logged answers.
