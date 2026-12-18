# PartyPlanner – Restaurant & Party Bill Calculator

A small Python program for a group of friends. One menu, three tools:

| Menu option | What it does |
|---|---|
| **1. Split a restaurant bill (with tip)** | Adds a tip and shares the total fairly – no paisa is lost. |
| **2. Plan a party pizza order** | Works out how many pizzas to order, the spare slices and the cost. |
| **3. Percentage helper** | Discount, mark-up, add GST, or reverse GST (find the price *before* GST). |

Every amount is shown with the rupee sign and two decimals, e.g. `₹1,250.50`.

*Module II – Intermediate. Combines case studies 9, 23 and 24.*

## Requirements

- Python 3.6 or newer (it uses f-strings). Developed and tested on Python 3.12.
- No extra libraries – only the standard library.
- A terminal that can show the ₹ symbol (UTF-8). If you see a broken symbol on Windows, run `chcp 65001` first.

## How to run

```bash
python partyplanner.py
```

Type the number of an option and press Enter. Answers in `[brackets]` are defaults – just press Enter to use them
(tip `[10]`, GST `[5]`, slices per guest `[3]`, slices per pizza `[8]`).
If you type something invalid the program explains the problem and asks again.

### Sample session (bill split)

```text
===== PartyPlanner =====
1. Split a restaurant bill (with tip)
2. Plan a party pizza order
3. Percentage helper (discount / mark-up / GST)
4. Quit
Choose 1-4: 1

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

More examples with hand calculations are in `WORKED_EXAMPLES.md`.

## The big idea: money in paise

Money is stored as whole **paise** (1 rupee = 100 paise, so ₹12.50 = 1250 paise).

- Whole numbers have no float errors (`0.1 + 0.2` is `0.30000000000000004` in Python).
- `//` (whole-number division) and `%` (remainder) can share money fairly: `each = total // people`,
  and the `total % people` leftover paise are given one each to that many people.
- Amounts are converted back to rupees only when printed, by the `show()` function.

## Formulas

| Feature | Formula |
|---|---|
| Tip | `tip = bill × tip% / 100` |
| Bill split | `each = total // people`, `extra = total % people` (the `extra` people pay 1 paisa more) |
| Pizzas (ceiling trick) | `pizzas = -(-slices // slices_per_pizza)` – `//` rounds down, the two minus signs make it round **up** |
| Discount / mark-up / add GST | `amount × rate / 100`, then subtract or add |
| Reverse GST | `base = total × 100 / (100 + rate)` – GST is **not** `rate%` of the final price |

Percentages are rounded **half-up** (`int(x + 0.5)`), the way shops round, instead of Python’s `round()`,
which rounds exact halves to the nearest even number.

## Named constants (top of `partyplanner.py`)

`RUPEE`, `PAISE_PER_RUPEE`, `PERCENT`, `DEFAULT_TIP`, `DEFAULT_GST`, `DEFAULT_SLICES_PER_PERSON`,
`DEFAULT_SLICES_PER_PIZZA`, `MAX_MONEY` (₹1 crore), `MAX_PEOPLE` (1000), `MAX_SLICES` (20).
Change them in one place to change the program’s limits and defaults. GST rates change, so check `DEFAULT_GST`.

## Input checking

The `ask_number`, `ask_whole` and `ask_money` functions keep asking until the answer is valid. They reject
letters, negative numbers, `nan`, numbers outside the allowed range, and decimals where a whole number is needed
(for example 2.5 people). A ₹ sign and commas in an amount (`₹1,000`) are accepted.

## Code layout

| Part of `partyplanner.py` | Purpose |
|---|---|
| Helpers: `to_paise`, `show`, `percent_of` | Convert, print and round money |
| Calculators: `split_bill`, `pizzas_needed`, `add_percent`, `take_percent`, `reverse_gst` | Only calculate – no `input()` or `print()`, so they are easy to test |
| Input functions: `ask_number`, `ask_whole`, `ask_money` | Ask until valid |
| Menu functions: `bill_split`, `party_order`, `percentage_helper`, `main` | Talk to the user |

## Running the tests

```bash
python -m unittest -v test_partyplanner
```

46 tests (typical, boundary and invalid inputs for every feature) – all pass.
See `TEST_REPORT.md` for the full results and how they were verified.

## Files

| File | What it is |
|---|---|
| `partyplanner.py` | The program |
| `test_partyplanner.py` | The 46 automated tests (keep it in the same folder as the program) |
| `WORKED_EXAMPLES.md` | Three hand-verified examples with matching program output |
| `TEST_REPORT.md` | Test results and how they were verified |
| `ANALYTICAL_NOTE.md` | Design choices, limitations and improvements |
| `PartyPlanner.pptx` | 13-slide presentation |
