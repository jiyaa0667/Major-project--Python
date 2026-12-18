# PartyPlanner – Worked Examples

Three examples, each **worked out by hand first**, then run through the real program.
The program output below is copied from an actual run of `partyplanner.py`
(typed answers are shown after each prompt). Each example is also automated as a test
(`BS01`, `PO01`, `RG01` in `test_partyplanner.py`), so the match is checked by the computer on every run.

---

## Example A – Bill split (menu option 1)

**Problem:** A ₹1,000 bill, 10% tip, shared by 3 friends.

**Hand calculation (money in paise, 1 rupee = 100 paise)**

| Step | Working | Result |
|---|---|---|
| Bill | ₹1,000 × 100 | 100,000 paise |
| Tip | 100,000 × 10 / 100 | 10,000 paise |
| Total | 100,000 + 10,000 | 110,000 paise = **₹1,100.00** |
| Each (at least) | 110,000 // 3 (3 × 36,666 = 109,998) | 36,666 paise |
| Left over | 110,000 % 3 | 2 paise |

So 2 people pay 1 paisa more: **2 pay ₹366.67 and 1 pays ₹366.66**.
Check: 2 × 36,667 + 36,666 = 110,000 paise – not a single paisa is lost.

**Program output**

```text
--- Bill split ---
Bill amount (₹): 1000
Tip % [10]: 10
Number of people: 3

Bill          : ₹1,000.00
Tip (10%)     : ₹100.00
Total to pay  : ₹1,100.00
110000 paise // 3 = 36666 paise each
110000 paise %  3 = 2 paise left over
2 person(s) pay ₹366.67
1 person(s) pay ₹366.66
```

✅ Hand calculation = program output.

---

## Example B – Party order (menu option 2)

**Problem:** 17 guests, 3 slices each, 8 slices per pizza, ₹450 per pizza.

**Hand calculation**

| Step | Working | Result |
|---|---|---|
| Slices needed | 17 × 3 | 51 |
| Pizzas (round UP) | 51 / 8 = 6.375 → 7 (ceiling trick: –(–51 // 8) = –(–7)) | 7 pizzas |
| Spare slices | 7 × 8 – 51 = 56 – 51 | 5 |
| Total cost | 7 × ₹450 | **₹3,150.00** |
| Cost per guest | 315,000 paise // 17 | 18,529 paise ≈ ₹185.29 |

**Program output**

```text
--- Party order (pizza) ---
Number of guests: 17
Slices per guest [3]: 3
Slices per pizza [8]: 8
Price of one pizza (₹): 450

Slices needed  : 17 x 3 = 51
Pizzas to order: 51 / 8 rounded UP = 7
Spare slices   : 5
Total cost     : 7 x ₹450.00 = ₹3,150.00
Cost per guest : about ₹185.29
```

✅ Hand calculation = program output.

---

## Example C – Reverse GST (menu option 3 → 4)

**Problem:** A price of ₹1,180 already includes 18% GST. Find the price before GST and the GST inside it.

**Hand calculation**

| Step | Working | Result |
|---|---|---|
| Price with GST | ₹1,180 × 100 | 118,000 paise |
| Price before GST | 118,000 × 100 / (100 + 18) = 11,800,000 / 118 | 100,000 paise = **₹1,000.00** |
| GST inside | 118,000 – 100,000 | 18,000 paise = **₹180.00** |

Check: 18% of ₹1,000 = ₹180 ✔. (The common mistake is taking 18% of the *final* price, ₹1,180, which would wrongly give ₹212.40.)

**Program output**

```text
--- Percentage helper ---
1. Discount
2. Mark-up
3. Add GST
4. Reverse GST (price already includes GST)
Choose 1-4: 4

Price including GST (₹): 1180
GST % [5]: 18
Price before GST: ₹1,180.00 x 100 / (100 + 18) = ₹1,000.00
GST inside price: ₹1,180.00 - ₹1,000.00 = ₹180.00
```

✅ Hand calculation = program output.
