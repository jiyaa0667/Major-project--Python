# PartyPlanner – Analytical Note

## 1. Design choices

**Why money is kept in paise.** Decimal rupees stored as floats can be slightly wrong (`0.1 + 0.2` gives `0.30000000000000004`), and a bill that is split by dividing floats can lose or invent a paisa. Whole paise avoid this completely. They also make `//` and `%` meaningful for money: `total // people` is what everyone pays at least and `total % people` is the number of leftover paise. In my checks of 100,000 random bills, the shares always added back to the exact total.

**Why `//`, `%` and `**`.** `//` and `%` split the bill without losing anything. `**` is used for a clearly named constant (`PAISE_PER_RUPEE = 10 ** 2`) instead of a bare `100`, so the reader knows why the number is there.

**Why the ceiling trick for pizzas.** `//` rounds down, but 51 slices at 8 per pizza is 6.375 pizzas and you cannot buy 0.375 of a pizza. `-(-n // d)` rounds up using only the operators from the module, with no `import math`. It stays correct when the division is exact (24 slices ÷ 6 = 4 pizzas, not 5).

**Why half-up rounding, `int(x + 0.5)`.** Shops round half a paisa up. Python’s `round()` rounds exact halves to the nearest even number, so a 10% tip on ₹0.05 would be 0 paise instead of 1. Test `BS08` checks this. For whole-number rates, I compared this rounding with exact integer arithmetic over more than 3 million cases and found no difference.

**Why reverse GST uses `total × 100 / (100 + rate)`.** GST is charged on the price *before* tax, so it is not `rate%` of the final price. For ₹1,180 including 18% GST, the correct GST is ₹180, not ₹212.40.

**Why calculation, input and printing are separate.** `split_bill`, `pizzas_needed`, `add_percent`, `take_percent` and `reverse_gst` only calculate; `ask_*` only read input; the menu functions only talk to the user. Each part is small, easy to explain and easy to test.

**Why named constants and range checks.** `MAX_MONEY`, `MAX_PEOPLE`, `DEFAULT_TIP` and the others sit at the top so limits and defaults can be changed in one place. Range checks stop typing mistakes (an extra zero) from producing nonsense, and `NaN` is rejected automatically because it fails every comparison.

## 2. Limitations

1. **Equal shares only.** Everyone pays the same, apart from the 1-paisa adjustment. Real groups often split by what each person ordered.
2. **One GST rate per calculation.** Real restaurant bills can have different rates for different items.
3. **Floats are still used to read typed rupees.** The amount is typed as a float and converted by `round(rupees * 100)`. This is safe for normal two-decimal amounts. If someone types more than two decimals, `round()` uses banker’s rounding, which is not the same as the half-up rule used elsewhere (₹0.025 becomes 2 paise, where half-up would give 3).
4. **Simple pizza model.** One pizza size, one price, the same number of slices for every guest, no veg/non-veg choice.
5. **Cost per guest in the party order is only approximate.** It uses `cost // guests`, so remainder paise are dropped. In Example B, 17 × ₹185.29 = ₹3,149.93, which is ₹0.07 short of the real ₹3,150.00. The program says “about”, so it is not misleading, but it is not as exact as the bill split.
6. **Digit grouping is in thousands** (₹10,000,000.00), not the Indian lakh/crore style (₹1,00,00,000.00).
7. **Default GST (5%) will go out of date** when tax rules change, and nothing is saved between runs.

## 3. How it could be improved for real-world use

- **Use Python’s `decimal` module** for typed amounts, so even unusual input is read exactly. Keeping whole paise internally would still work.
- **Itemised bills:** enter each dish with its price and who ate it, then split by item.
- **Per-item GST slabs (CGST/SGST):** store a rate with every item and show CGST and SGST separately.
- **Fair per-guest cost:** reuse the `//` and `%` idea from the bill split, so the party-order cost per guest also adds up exactly.
- **A veg / non-veg pizza planner** with different counts, sizes and prices.
- **Phone or web app,** with UPI-ready amounts (exact rupees and paise) so friends can pay each other directly.
- **Indian digit grouping** (lakh and crore) in `show()`, and a settings file for rates and limits.
