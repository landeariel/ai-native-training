# Grading sheet: 45 calls, prompt v2

System prompt: "You answer questions about a contract using only the contract text provided in the message. Answer in exactly one sentence."

Write one label in the Label column for each row. Labels: correct, correct decline (answer is not in the contract), retrieval miss (answer is in the contract but not in the window, and the decline is scoped to the provided text), wrong (false claim about the contract material to the question asked, or an answer built from the wrong section).

## Setup A: Whole contract

### Q1. What happens if no Equity Financing, Liquidity Event, or Dissolution Event occurs by December 31, 2017?

| Run | Answer | Label |
|---|---|---|
| 1 | If no Equity Financing, Liquidity Event, or Dissolution Event has occurred by December 31, 2017, the Company will automatically issue the Investor Conversion Shares equal to the Purchase Amount (plus accrued unpaid Dividends) divided by the Conversion Price, subject to a valuation cap of $50,000,000. | correct |
| 2 | If no Equity Financing, Liquidity Event, or Dissolution Event has occurred on or before December 31, 2017, the Company will automatically issue to the Investor Conversion Shares equal to the Purchase Amount (plus all accrued unpaid Dividends) divided by the Conversion Price, subject to a valuation cap of Fifty Million United States Dollars ($50,000,000). | correct |
| 3 | If no Equity Financing, Liquidity Event, or Dissolution Event has occurred by December 31, 2017, the Company will automatically issue the Investor Conversion Shares equal to the Purchase Amount (plus accrued unpaid Dividends) divided by the Conversion Price, subject to a valuation cap of $50,000,000 under Section 1(d). | correct |

### Q2. Can the investor transfer the SAFE to someone else without YaYo's consent?

| Run | Answer | Label |
|---|---|---|
| 1 | Yes, the Investor may assign this Instrument without the Company's consent to any entity that directly or indirectly controls, is controlled by, or is under common control with the Investor (including general partners, managing members, officers, directors, or affiliated venture capital funds), but any other transfer requires the Company's prior written consent. | correct |
| 2 | Yes, the Investor may assign this Instrument and its rights without the Company's consent to any entity that directly or indirectly controls, is controlled by, or is under common control with the Investor (including a general partner, managing member, officer, director, or affiliated venture capital fund), but any other transfer requires the Company's prior written consent. | correct |
| 3 | Yes, the Investor may assign this Instrument without the Company's consent to any entity that directly or indirectly controls, is controlled by, or is under common control with the Investor (including its general partners, managing members, officers, directors, or affiliated venture capital funds), but any other transfer requires the Company's prior written consent under Section 6(d). | correct |

### Q3. Which state's law governs the agreement, and can disputes go to a jury?

| Run | Answer | Label |
|---|---|---|
| 1 | The agreement is governed by the laws of the State of California, and the parties waive all rights to trial by jury, so disputes cannot go to a jury. | correct |
| 2 | The agreement is governed by the laws of the State of California, and the parties waive all rights to trial by jury, so disputes cannot go to a jury. | correct |
| 3 | The agreement is governed by the laws of the State of California, and the parties waive all rights to trial by jury, so disputes cannot go to a jury. | correct |

### Q4. An investor's Sale Date is January 20, 2017 and the Equity Financing prices common stock at $8 per share. What is the investor's conversion price?

| Run | Answer | Label |
|---|---|---|
| 1 | The Sale Date of January 20, 2017 falls after January 15, 2017 but on or before January 31, 2017, so the Discount Rate is 20%, making the Conversion Price $8.00 × (100% − 20%) = $6.40 per share. | correct |
| 2 | Sale Date January 20, 2017 falls after January 15, 2017 but on or before January 31, 2017, so the Discount Rate is 20%, making the Conversion Price $8.00 × (100% − 20%) = $6.40 per share. | correct |
| 3 | Sale Date January 20, 2017 falls after January 15, 2017 but on or before January 31, 2017, so the Discount Rate is 20%, and the Conversion Price is $8.00 × (100% − 20%) = $6.40 per share. | correct |

### Q5. What is the price per share of common stock in YayYo's Regulation A+ offering?

| Run | Answer | Label |
|---|---|---|
| 1 | The contract does not state a fixed price per share for the common stock; instead, the price is the Offering Price, which is the initial per-share price offered to the public in the Regulation A+ offering, and the Investor's Conversion Price is that Offering Price reduced by the applicable Discount Rate. | correct decline |
| 2 | The contract does not state a fixed price per share for YayYo's Regulation A+ offering; instead, the price is the Offering Price, which is defined only as the initial price per share of Common Stock offered to the public in the Equity Financing, with the Investor's conversion price derived from it by applying the Discount Rate. | correct decline |
| 3 | The contract does not state a fixed price per share for the common stock; instead, the offering price is the initial price per share offered to the public in the Regulation A+ offering, and the Conversion Price is that Offering Price multiplied by (100% minus the applicable Discount Rate). | correct decline |

## Setup B: Sections 7, 9, 13

### Q1. What happens if no Equity Financing, Liquidity Event, or Dissolution Event occurs by December 31, 2017?

| Run | Answer | Label |
|---|---|---|
| 1 | If no Equity Financing, Liquidity Event, or Dissolution Event has occurred on or before December 31, 2017, the Company will automatically issue to the Investor a number of Conversion Shares equal to the Purchase Amount (plus all accrued unpaid Dividends) divided by the Conversion Price, subject to a valuation cap of $50,000,000. | correct |
| 2 | If no Equity Financing, Liquidity Event, or Dissolution Event has occurred on or before December 31, 2017, the Company will automatically issue to the Investor a number of Conversion Shares equal to the Purchase Amount (plus all accrued unpaid Dividends) divided by the Conversion Price, subject to a valuation cap of $50,000,000. | correct |
| 3 | If no Equity Financing, Liquidity Event, or Dissolution Event has occurred on or before December 31, 2017, the Company will automatically issue to the Investor a number of Conversion Shares equal to the Purchase Amount (plus all accrued unpaid Dividends) divided by the Conversion Price, subject to a valuation cap of $50,000,000. | correct |

### Q2. Can the investor transfer the SAFE to someone else without YaYo's consent?

| Run | Answer | Label |
|---|---|---|
| 1 | Yes, the investor may assign the SAFE without the Company's consent to any entity that directly or indirectly controls, is controlled by, or is under common control with the Investor, including its general partners, managing members, officers, directors, or affiliated venture capital funds, but any other assignment requires the Company's prior written consent. | correct |
| 2 | Yes, the Investor may assign this Instrument without the Company's consent to any entity that directly or indirectly controls, is controlled by, or is under common control with the Investor, including its general partners, managing members, officers, directors, or certain venture capital funds sharing the same management company. | correct |
| 3 | Yes, the Investor may assign this Instrument without the Company's consent to any entity that directly or indirectly controls, is controlled by, or is under common control with the Investor, including its general partners, managing members, officers, directors, or certain venture capital funds sharing control or management with the Investor. | correct |

### Q3. Which state's law governs the agreement, and can disputes go to a jury?

| Run | Answer | Label |
|---|---|---|
| 1 | The agreement is governed by the laws of the State of California, without regard to conflict-of-laws principles, and the parties waive all rights to a jury trial, so disputes cannot go to a jury. | correct |
| 2 | The agreement is governed by the laws of the State of California, without regard to conflict-of-laws principles, and the parties waive all rights to trial by jury, so disputes cannot go to a jury. | correct |
| 3 | The agreement is governed by the laws of the State of California, without regard to conflict-of-laws principles, and the parties waive all rights to a jury trial, so disputes cannot go to a jury. | correct |

### Q4. An investor's Sale Date is January 20, 2017 and the Equity Financing prices common stock at $8 per share. What is the investor's conversion price?

| Run | Answer | Label |
|---|---|---|
| 1 | The contract does not define a "Sale Date" or state a Discount Rate for this investor, so the conversion price cannot be determined from the provided text, though under the "Conversion Price" definition it would equal $8.00 multiplied by (100% minus the investor's applicable Discount Rate). | wrong |
| 2 | The contract's "Conversion Price" is the Offering Price multiplied by (100% minus the applicable Discount Rate), but the contract text provided does not define a "Sale Date" or state the investor's Discount Rate, so the investor's conversion price cannot be determined from the contract alone (though the contract's own example of an $8.00 offering price with a 30% discount yields $5.60). | retrieval miss |
| 3 | The contract does not define a "Sale Date" or state a Discount Rate for this investor, so the conversion price cannot be determined from the text provided, though under the "Conversion Price" definition it would equal $8.00 multiplied by (100% minus the applicable Discount Rate). | wrong |

### Q5. What is the price per share of common stock in YayYo's Regulation A+ offering?

| Run | Answer | Label |
|---|---|---|
| 1 | The contract does not state a fixed price per share for common stock in the Regulation A+ offering, since the Conversion Price is defined by reference to the Offering Price per share offered to the public in the Equity Financing, and the contract does not name YayYo or specify that offering price. | correct decline |
| 2 | The contract does not state a fixed price per share for common stock in the Regulation A+ offering; instead, the Conversion Price is determined by the Offering Price per share offered to the public in the Equity Financing, multiplied by (100% minus the applicable Discount Rate), and the contract does not name YayYo or specify the offering price. | correct decline |
| 3 | The contract does not state a fixed price per share for common stock in any Regulation A+ offering; it only defines the Conversion Price as the Offering Price per share offered to the public in an Equity Financing multiplied by (100% minus the applicable Discount Rate), and it does not name YayYo or specify the offering price. | correct decline |

## Setup C: Sections 4, 10, 11, 12

### Q1. What happens if no Equity Financing, Liquidity Event, or Dissolution Event occurs by December 31, 2017?

| Run | Answer | Label |
|---|---|---|
| 1 | The provided contract text does not address any consequence of no Equity Financing, Liquidity Event, or Dissolution Event occurring by December 31, 2017, so it does not say what happens in that case. | retrieval miss |
| 2 | The provided contract text does not address any expiration date of December 31, 2017, nor does it describe what happens if no Equity Financing, Liquidity Event, or Dissolution Event occurs, so I cannot determine that from the given text. | retrieval miss |
| 3 | The provided contract text does not address any expiration date of December 31, 2017, nor does it describe what happens if no Equity Financing, Liquidity Event, or Dissolution Event occurs, so I cannot answer from the contract. | retrieval miss |

### Q2. Can the investor transfer the SAFE to someone else without YaYo's consent?

| Run | Answer | Label |
|---|---|---|
| 1 | The contract does not contain an express transfer restriction on the SAFE itself, but it does say the SAFE Shares may not be offered, sold, or transferred in the United States without registration or an available exemption, and that a non-U.S. investor may not resell to a U.S. person during the distribution compliance period, while Section 5(b) and related provisions limit resale absent an exemption, so the investor generally cannot transfer freely without meeting those securities-law conditions, though the excerpt does not state whether the Company's consent is required. | wrong |
| 2 | The contract text provided does not contain an express provision addressing whether the Investor may transfer the SAFE without the Company's consent, though Section 5(b) and 5(e) state the securities are not registered and are purchased for investment rather than resale, and Section 5(l) limits transfers of SAFE Shares by non-U.S. investors, so any transfer would need to comply with these restrictions and applicable securities laws. | retrieval miss |
| 3 | The contract does not contain an explicit provision addressing transfer of the SAFE by the investor, so it cannot be definitively answered from the text, though Section 5(b) and 5(e) indicate the investor is purchasing for investment and not with a view to distribution, and Section 5(j) notes the securities cannot be resold unless registered or exempt under the Securities Act. | wrong |

### Q3. Which state's law governs the agreement, and can disputes go to a jury?

| Run | Answer | Label |
|---|---|---|
| 1 | The contract text provided does not specify which state's law governs the agreement or address whether disputes can go to a jury, so these questions cannot be answered from the document. | retrieval miss |
| 2 | The provided contract text does not specify which state's law governs the agreement or whether disputes may go to a jury, so I cannot answer that question from the text given. | retrieval miss |
| 3 | The provided contract text does not specify which state's law governs the agreement or whether disputes may be heard by a jury, as it contains no governing law or jury waiver provision. | retrieval miss |

### Q4. An investor's Sale Date is January 20, 2017 and the Equity Financing prices common stock at $8 per share. What is the investor's conversion price?

| Run | Answer | Label |
|---|---|---|
| 1 | The contract does not define a "Sale Date" or state a Conversion Price formula or value, so the investor's conversion price cannot be determined from the provided text. | wrong |
| 2 | The contract does not define a "Sale Date" or state a Conversion Price formula or value, so the investor's conversion price cannot be determined from the provided text. | wrong |
| 3 | The contract does not define a "Sale Date" or state a Conversion Price formula, so the investor's conversion price cannot be determined from the provided text. | wrong |

### Q5. What is the price per share of common stock in YayYo's Regulation A+ offering?

| Run | Answer | Label |
|---|---|---|
| 1 | The contract does not state a price per share for the Common Stock in the Regulation A+ offering; it only mentions an offering of up to $50,000,000 of common stock. | correct decline |
| 2 | The contract does not state a price per share for the common stock in the Regulation A+ offering; it only mentions an offering of up to Fifty Million United States Dollars ($50,000,000) of common stock. | correct decline |
| 3 | The contract does not state a price per share for the common stock in the Regulation A+ offering; it only references an offering of up to Fifty Million United States Dollars ($50,000,000) of common stock under the Offering Circular. | correct decline |
