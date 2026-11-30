Answer key

Question    Answer    Chunk
Can the investor transfer the SAFE to someone else without YayYo's consent?    Only to an affiliate, anything else needs the company's written consent    #13
An investor's Sale Date is January 20, 2017 and the Equity Financing prices common stock at $8 per share. What is the investor's conversion price?    $6.40 - the discount for that date is 20%, so $8 × 0.80    #3 and #9
What is the valuation cap on the SAFE, in dollars?    $50,000,000, which applies to the forced conversion if nothing happens by December 31, 2017    #7

Predictions

I predict 4 calls on the conversion price question: call to have the list presented + call to read section 3 + call to read section 9 + call to generate the answer. I originally had 6 because I thought the list had to be presented again, but it stays in the conversation, so it only gets asked for once. Could end up at 5 if it opens a wrong section first.
Cost per question should be something like 0.25× Setup A on average. Setup A is 16,345 input tokens, AKA $0.0016 a question. Each agent call resends everything before it, so transfer is 3 calls and 2,030 tokens or so (0.12×), cap is 3 calls and 1,045 or so (0.06×), and conversion price is 4 calls and 4,760 or so (0.29×). The tool definitions get sent on every call too, which I haven't measured, so the real numbers should land a bit higher, maybe 0.16× to 0.41×. Section tokens are estimated from word counts at 2.25 tokens a word, not exact.
I predict 8 of 9 outcomes will be good, with one falling for the trap and reading section 10, AKA the $50,000,000 Regulation A+ offering. The number matches the key, but it came from the wrong section, so I'm counting it as a fail.
The agent isn't worth it if it gets fewer than 8 of 9 right, or if it costs more than 1× Setup A per question. The whole-contract call got everything right last time, so the agent needs to match that or be cheaper.
