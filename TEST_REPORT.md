# PartyPlanner – Test Report

**Result: 46 of 46 tests passed.**  Every feature was tested with typical, boundary and invalid inputs.

## 1. How the results were verified

1. **Expected values worked out by hand first.** The arithmetic for each test is written in the tables below (“Hand calculation”) and in `test_partyplanner.py`. The program was run only afterwards.
2. **The program is driven like a real user.** The typed answers are fed to `input()` and everything printed is captured – menu prompts, error messages and results.
3. **Automatic exact-match comparison.** The captured lines must equal the hand-written expected lines exactly (every character, including ₹ signs, commas and decimals).
4. **Invalid inputs must be refused and re-asked.** Each invalid test types wrong answers first; the expected output contains the exact error message for each, followed by the correct result once a valid answer is typed.
5. **The tests can fail.** Five deliberate bugs were put into a copy of the program (no half-up rounding, floor instead of ceiling for pizzas, lost remainder, wrong reverse-GST formula, range check removed); the suite failed every time (4, 7, 6, 4 and 8 failing tests respectively), so a pass is meaningful.

Run it yourself: `python -m unittest -v test_partyplanner`

## 2. Summary

| Feature | Tests | Typical | Boundary | Invalid | Passed |
|---|---:|---:|---:|---:|---:|
| Bill split | 11 | 4 | 5 | 2 | 11 |
| Party order | 9 | 3 | 4 | 2 | 9 |
| Discount | 5 | 2 | 2 | 1 | 5 |
| Mark-up | 5 | 2 | 2 | 1 | 5 |
| Add GST | 5 | 3 | 1 | 1 | 5 |
| Reverse GST | 6 | 3 | 2 | 1 | 6 |
| Formatting | 4 | 1 | 2 | 1 | 4 |
| Menu | 1 | 1 | 0 | 0 | 1 |
| **Total** | **46** | **19** | **18** | **9** | **46** |

*The Menu feature has one end-to-end test that covers a bad choice (invalid), a normal run and Quit.*

## 3. Detailed results

### 3.1 Bill split

| ID | Type | What is tested | Typed input (⏎ = just Enter) | Hand calculation | Result |
|---|---|---|---|---|---|
| BS01 | Typical | Example A: Rs 1,000, 10% tip, 3 friends | `1000, 10, 3` | bill 100000p; tip 100000x10/100 = 10000p; total 110000p; 110000 // 3 = 36666 r 2 -> 2 pay 36667p, 1 pays 36666p | ✅ Pass |
| BS02 | Typical | Press Enter for the default 10% tip | `1200, ⏎, 4` | tip 10% of 120000 = 12000; total 132000; 132000 // 4 = 33000 r 0 | ✅ Pass |
| BS03 | Typical | Custom 15% tip, 5 people | `2500, 15, 5` | tip 15% of 250000 = 37500; total 287500; 287500 // 5 = 57500 r 0 | ✅ Pass |
| BS04 | Typical | Decimal bill and decimal tip (12.5%) | `850.50, 12.5, 2` | bill 85050p; tip 85050x12.5/100 = 10631.25 -> 10631p; total 95681p; 95681 // 2 = 47840 r 1 | ✅ Pass |
| BS05 | Boundary | One person, 0% tip | `500, 0, 1` | tip 0; total 50000p; 50000 // 1 = 50000 r 0 | ✅ Pass |
| BS06 | Boundary | Bill of Rs 0 | `0, 10, 3` | all amounts are 0; 0 // 3 = 0 r 0 | ✅ Pass |
| BS07 | Boundary | Smallest bill (1 paisa), 100% tip, 3 people | `0.01, 100, 3` | bill 1p; tip 1x100/100 = 1p; total 2p; 2 // 3 = 0 r 2 -> 2 pay 1p, 1 pays 0p | ✅ Pass |
| BS08 | Boundary | Tip of exactly half a paisa rounds UP | `0.05, 10, 1` | bill 5p; tip 5x10/100 = 0.5p -> half-up = 1p; total 6p (banker's round() would give 0) | ✅ Pass |
| BS09 | Boundary | Largest bill (Rs 1 crore), 1000 people | `10000000, 10, 1000` | bill 1,000,000,000p; tip 10% = 100,000,000p; total 1,100,000,000p; // 1000 = 1,100,000p = Rs 11,000.00 | ✅ Pass |
| BS10 | Invalid | Letters, negative, 150%, nan, 0 people, 2.5 people | `abc, -50, 1000, 150, nan, 10, 0, 2.5, 3` | each bad answer is refused with its message and asked again; the final valid answers give the same result as BS01 | ✅ Pass |
| BS11 | Invalid | Rs sign and commas accepted; 1001 people and empty answer refused | `₹1,000, ⏎, 1001, ⏎, 3` | '₹1,000' is read as 1000; empty tip uses the default 10%; 1001 > 1000 refused; empty people (no default) refused; result = BS01 | ✅ Pass |

### 3.2 Party order

| ID | Type | What is tested | Typed input (⏎ = just Enter) | Hand calculation | Result |
|---|---|---|---|---|---|
| PO01 | Typical | Example B: 17 guests x 3 slices, 8 per pizza, Rs 450 | `17, 3, 8, 450` | 17x3 = 51 slices; 51/8 = 6.375 -> 7 pizzas; 7x8 = 56, spare 5; 7x45000p = 315000p; 315000 // 17 = 18529 | ✅ Pass |
| PO02 | Typical | Press Enter for default slices (3 each, 8 per pizza) | `10, ⏎, ⏎, 300` | 10x3 = 30; 30/8 = 3.75 -> 4 pizzas; spare 32-30 = 2; cost 4x300 = 1200; 120000 // 10 = 12000p | ✅ Pass |
| PO03 | Typical | Exact fit: 24 slices, 6 per pizza (ceiling stays 4) | `12, 2, 6, 399.50` | 12x2 = 24; 24/6 = 4 exactly -> 4 pizzas, spare 0; 4x39950p = 159800p; 159800 // 12 = 13316 | ✅ Pass |
| PO04 | Boundary | Smallest order: 1 guest, 1 slice | `1, 1, 8, 100` | 1 slice needs 1 pizza (1/8 rounds UP); spare 8-1 = 7; cost 100; per guest 100 | ✅ Pass |
| PO05 | Boundary | One slice over a full pizza count (33 slices) | `11, 3, 8, 250` | 11x3 = 33; 33/8 = 4.125 -> 5 pizzas; spare 40-33 = 7; cost 1250; 125000 // 11 = 11363 | ✅ Pass |
| PO06 | Boundary | Largest order: 1000 guests, 20 slices each, 20 per pizza | `1000, 20, 20, 100` | 1000x20 = 20000 slices; /20 = 1000 pizzas, spare 0; 1000x100 = 100,000; per guest 100 | ✅ Pass |
| PO07 | Boundary | Free pizza (price Rs 0) | `5, 2, 8, 0` | 5x2 = 10; 10/8 = 1.25 -> 2 pizzas; spare 16-10 = 6; all costs 0 | ✅ Pass |
| PO08 | Invalid | 0, negative, letters, 2.5, 21, negative price | `0, -3, abc, 17, 2.5, 21, 3, 0, 8, -1, 450` | each bad answer refused and re-asked; final valid answers give the same result as PO01 | ✅ Pass |
| PO09 | Invalid | nan slices, empty price refused, Rs sign accepted | `17, nan, 3, ⏎, ⏎, ₹450` | 'nan' fails the range check; empty price (no default) refused; empty slices-per-pizza uses default 8; '₹450' read as 450; result = PO01 | ✅ Pass |

### 3.3 Discount

| ID | Type | What is tested | Typed input (⏎ = just Enter) | Hand calculation | Result |
|---|---|---|---|---|---|
| DI01 | Typical | Rs 2,000 less 15% | `1, 2000, 15` | 15% of 200000p = 30000p; 200000 - 30000 = 170000p = Rs 1,700 | ✅ Pass |
| DI02 | Typical | Rs 999.99 less 20% (needs rounding) | `1, 999.99, 20` | 99999 x 20/100 = 19999.8 -> 20000p; 99999 - 20000 = 79999p | ✅ Pass |
| DI03 | Boundary | 0% discount | `1, 500, 0` | 0% of anything is 0, price unchanged | ✅ Pass |
| DI04 | Boundary | 100% discount | `1, 500, 100` | 100% of 50000p = 50000p; 50000 - 50000 = 0 | ✅ Pass |
| DI05 | Invalid | Menu 5; letters, negative price; 101% and nan | `5, 1, abc, -100, 2000, 101, nan, 15` | bad menu choice, bad price and bad rates all refused; result = DI01 | ✅ Pass |

### 3.4 Mark-up

| ID | Type | What is tested | Typed input (⏎ = just Enter) | Hand calculation | Result |
|---|---|---|---|---|---|
| MU01 | Typical | Rs 800 plus 25% | `2, 800, 25` | 25% of 80000p = 20000p; 80000 + 20000 = 100000p = Rs 1,000 | ✅ Pass |
| MU02 | Typical | Rs 249.99 plus 40% (needs rounding) | `2, 249.99, 40` | 24999 x 40/100 = 9999.6 -> 10000p; 24999 + 10000 = 34999p | ✅ Pass |
| MU03 | Boundary | 0% mark-up | `2, 800, 0` | 0% adds nothing | ✅ Pass |
| MU04 | Boundary | Maximum 1000% mark-up | `2, 100, 1000` | 1000% of 10000p = 100000p; 10000 + 100000 = 110000p | ✅ Pass |
| MU05 | Invalid | Menu 0; empty cost; 1000.5% and negative % | `0, 2, ⏎, ₹800, 1000.5, -5, 25` | menu 0 refused; empty cost refused; 1000.5 and -5 outside 0-1000 refused; result = MU01 | ✅ Pass |

### 3.5 Add GST

| ID | Type | What is tested | Typed input (⏎ = just Enter) | Hand calculation | Result |
|---|---|---|---|---|---|
| AG01 | Typical | Rs 1,000 plus 18% GST | `3, 1000, 18` | 18% of 100000p = 18000p; 100000 + 18000 = 118000p = Rs 1,180 | ✅ Pass |
| AG02 | Typical | Press Enter for default GST (5%) | `3, 2000, ⏎` | 5% of 200000p = 10000p; total 210000p | ✅ Pass |
| AG03 | Typical | Rs 99.99 plus 18% (needs rounding) | `3, 99.99, 18` | 9999 x 18/100 = 1799.82 -> 1800p; 9999 + 1800 = 11799p | ✅ Pass |
| AG04 | Boundary | Price of Rs 0 | `3, 0, 18` | 18% of 0 is 0 | ✅ Pass |
| AG05 | Invalid | Letters, over-limit price; GST 100.5% | `3, abc, 10000001, 1000, 100.5, 18` | letters refused; Rs 10000001 is above the Rs 1 crore limit; 100.5% above 100; result = AG01 | ✅ Pass |

### 3.6 Reverse GST

| ID | Type | What is tested | Typed input (⏎ = just Enter) | Hand calculation | Result |
|---|---|---|---|---|---|
| RG01 | Typical | Example C: Rs 1,180 including 18% GST | `4, 1180, 18` | 118000 x 100 / 118 = 100000p = Rs 1,000; GST = 118000 - 100000 = 18000p = Rs 180 | ✅ Pass |
| RG02 | Typical | Press Enter for default GST (5%) | `4, 1050, ⏎` | 105000 x 100 / 105 = 100000p; GST = 5000p = Rs 50 | ✅ Pass |
| RG03 | Typical | Rs 999 including 12% GST (needs rounding) | `4, 999, 12` | 99900 x 100 / 112 = 89196.43 -> 89196p; GST = 99900 - 89196 = 10704p | ✅ Pass |
| RG04 | Boundary | Price of Rs 0 | `4, 0, 18` | 0 stays 0 | ✅ Pass |
| RG05 | Boundary | 0% GST: base equals the price | `4, 500, 0` | 50000 x 100 / 100 = 50000p; GST = 0 | ✅ Pass |
| RG06 | Invalid | Letter menu choice, negative price, letters, nan and 101% | `x, 4, -5, abc, 1180, nan, 101, 18` | every bad answer refused and re-asked; result = RG01 | ✅ Pass |

### 3.7 Formatting

| ID | Type | What is tested | Typed input (⏎ = just Enter) | Hand calculation | Result |
|---|---|---|---|---|---|
| FM01 | Typical | Paise shown as rupees with commas and 2 decimals | function calls (no typing) | 125050p = 1250.50 -> thousands comma; 110000p = 1100.00; 36667p = 366.67 | ✅ Pass |
| FM02 | Boundary | Smallest amounts: 0, 1, 99 and 100 paise | function calls (no typing) | paise / 100 with exactly 2 decimals | ✅ Pass |
| FM03 | Boundary | Largest amount (Rs 1 crore) and a plain thousand | function calls (no typing) | 100000p = 1000.00; 1,000,000,000p = 10,000,000.00 (commas every 3 digits) | ✅ Pass |
| FM04 | Invalid | Rupees to paise despite float error; lone Rs sign refused | function calls (no typing) | 1250.5 x 100 = 125050; 0.1+0.2 = 0.30000000000000004 -> 30p after round(); '₹' alone is empty -> refused; '₹1,250.50' -> 125050p | ✅ Pass |

### 3.8 Menu

| ID | Type | What is tested | Typed input (⏎ = just Enter) | Hand calculation | Result |
|---|---|---|---|---|---|
| MN01 | Typical | Bad choice, then bill split, then Quit | `7, 1, 1000, 10, 3, 4` | '7' refused and menu shown again; '1' runs BS01; '4' prints Goodbye! and ends | ✅ Pass |

## 4. Extra checks (beyond the 46 tests)

These were run once while preparing this report, to test the rounding and fairness claims more widely:

- **Percentage rounding:** `percent_of` was compared with exact whole-number half-up rounding for every amount from 0 to 30,000 paise and 105 rates (0–100 plus 0.5, 2.5, 7.5, 12.5): 3,150,105 combinations, **0 mismatches**.
- **Reverse GST rounding:** `reverse_gst` was compared the same way for every amount from 0 to 30,000 paise and every whole rate 0–100: 3,030,101 combinations, **0 mismatches**.
- **No paisa lost or created:** for 100,000 random bills (up to ₹1 crore), tips (0, 5, 10, 12.5, 15, 18, 100%) and groups (1–1000 people), `extra × (each + 1) + (people – extra) × each` always equalled the total.

## 5. Observations

- **All 46 tests pass and no bug was found in the three calculators.**
- **Cost per guest in the party order is approximate.** The program uses `cost // guests`, so the remainder paise are dropped. In Example B, 17 × ₹185.29 = ₹3,149.93, which is ₹0.07 less than the real ₹3,150.00. The program already labels this “about”, so it is honest, but unlike the bill split it is not an exact share. See the Analytical Note.
- **Digits are grouped in thousands** (₹10,000,000.00), not in the Indian lakh/crore style (₹1,00,00,000.00). This is correct output, just a presentation choice.
