"""Test suite for PartyPlanner - 46 tests: typical, boundary and invalid inputs
for every feature.

HOW THE RESULTS ARE VERIFIED
  1. Every expected output below was worked out BY HAND first (the working is
     in each case's "note"), before the program was run.
  2. The program is then driven exactly like a user: the typed answers are fed
     to input() and everything it prints is captured.
  3. The captured lines must match the expected lines EXACTLY (automatic
     exact-match comparison).
  4. Invalid inputs must be refused with the right message and asked again.

Run:   python -m unittest -v test_partyplanner
"""

import io
import unittest
from contextlib import redirect_stdout
from unittest import mock

import partyplanner as pp


# ---------------------------------------------------------------- helpers
def run(func, answers):
    """Run func() with `answers` typed in order; return the printed lines."""
    out = io.StringIO()
    with mock.patch("builtins.input", side_effect=list(answers)), redirect_stdout(out):
        func()
    return [line for line in out.getvalue().splitlines() if line.strip()]


def row(label, value, width=14):
    """A label padded to a fixed width, then ': value' (layout only)."""
    return label.ljust(width) + ": " + value


BILL_H = ["--- Bill split ---"]
PARTY_H = ["--- Party order (pizza) ---"]
PCT_H = ["--- Percentage helper ---", "1. Discount", "2. Mark-up",
         "3. Add GST", "4. Reverse GST (price already includes GST)"]
MENU = ["===== PartyPlanner =====", "1. Split a restaurant bill (with tip)",
        "2. Plan a party pizza order",
        "3. Percentage helper (discount / mark-up / GST)", "4. Quit"]

E_NUM = "  Please type a number (example: 250.50)."
E_WHOLE = "  Please enter a whole number."
E_MONEY = "  Please enter a number from 0 to 10000000."
E_PCT = "  Please enter a number from 0 to 100."
E_MARK = "  Please enter a number from 0 to 1000."
E_PEOPLE = "  Please enter a number from 1 to 1000."
E_SLICES = "  Please enter a number from 1 to 20."
E_CHOICE = "  Please enter a number from 1 to 4."


def bill(b, tip_label, tip, total, tp, each, extra, tail):
    return (BILL_H + [row("Bill", b), row(f"Tip ({tip_label}%)", tip),
                      row("Total to pay", total),
                      f"{tp} paise // {tail[0]} = {each} paise each",
                      f"{tp} paise %  {tail[0]} = {extra} paise left over"] + tail[1:])


def party(g, s, spp, needed, pizzas, spare, price, cost, per):
    return PARTY_H + [
        row("Slices needed", f"{g} x {s} = {needed}", 15),
        row("Pizzas to order", f"{needed} / {spp} rounded UP = {pizzas}", 15),
        row("Spare slices", str(spare), 15),
        row("Total cost", f"{pizzas} x {price} = {cost}", 15),
        row("Cost per guest", f"about {per}", 15)]


BS1_EXPECTED = bill("₹1,000.00", "10", "₹100.00", "₹1,100.00", 110000, 36666, 2,
                    ["3", "2 person(s) pay ₹366.67", "1 person(s) pay ₹366.66"])
PO1_EXPECTED = party(17, 3, 8, 51, 7, 5, "₹450.00", "₹3,150.00", "₹185.29")
D1_EXPECTED = PCT_H + ["Discount: ₹2,000.00 x 15% = ₹300.00 off",
                       "You pay : ₹2,000.00 - ₹300.00 = ₹1,700.00"]
M1_EXPECTED = PCT_H + ["Mark-up      : ₹800.00 x 25% = ₹200.00",
                       "Selling price: ₹800.00 + ₹200.00 = ₹1,000.00"]
G1_EXPECTED = PCT_H + ["GST  : ₹1,000.00 x 18% = ₹180.00",
                       "Total: ₹1,000.00 + ₹180.00 = ₹1,180.00"]
R1_EXPECTED = PCT_H + ["Price before GST: ₹1,180.00 x 100 / (100 + 18) = ₹1,000.00",
                       "GST inside price: ₹1,180.00 - ₹1,000.00 = ₹180.00"]


# ------------------------------------------------------------------ cases
# Each case: id, feature, kind, what is tested, typed answers, how to run,
# expected lines, and the hand calculation.
CASES = []


def case(cid, feature, kind, title, answers, func, expected, note):
    CASES.append(dict(id=cid, feature=feature, kind=kind, title=title,
                      answers=answers, func=func, expected=expected, note=note))


# ===== 1. BILL SPLIT (11) ================================================
case("BS01", "Bill split", "Typical", "Example A: Rs 1,000, 10% tip, 3 friends",
     ["1000", "10", "3"], pp.bill_split, BS1_EXPECTED,
     "bill 100000p; tip 100000x10/100 = 10000p; total 110000p; "
     "110000 // 3 = 36666 r 2 -> 2 pay 36667p, 1 pays 36666p")

case("BS02", "Bill split", "Typical", "Press Enter for the default 10% tip",
     ["1200", "", "4"], pp.bill_split,
     bill("₹1,200.00", "10", "₹120.00", "₹1,320.00", 132000, 33000, 0,
          ["4", "Everyone pays ₹330.00"]),
     "tip 10% of 120000 = 12000; total 132000; 132000 // 4 = 33000 r 0")

case("BS03", "Bill split", "Typical", "Custom 15% tip, 5 people",
     ["2500", "15", "5"], pp.bill_split,
     bill("₹2,500.00", "15", "₹375.00", "₹2,875.00", 287500, 57500, 0,
          ["5", "Everyone pays ₹575.00"]),
     "tip 15% of 250000 = 37500; total 287500; 287500 // 5 = 57500 r 0")

case("BS04", "Bill split", "Typical", "Decimal bill and decimal tip (12.5%)",
     ["850.50", "12.5", "2"], pp.bill_split,
     bill("₹850.50", "12.5", "₹106.31", "₹956.81", 95681, 47840, 1,
          ["2", "1 person(s) pay ₹478.41", "1 person(s) pay ₹478.40"]),
     "bill 85050p; tip 85050x12.5/100 = 10631.25 -> 10631p; total 95681p; "
     "95681 // 2 = 47840 r 1")

case("BS05", "Bill split", "Boundary", "One person, 0% tip",
     ["500", "0", "1"], pp.bill_split,
     bill("₹500.00", "0", "₹0.00", "₹500.00", 50000, 50000, 0,
          ["1", "Everyone pays ₹500.00"]),
     "tip 0; total 50000p; 50000 // 1 = 50000 r 0")

case("BS06", "Bill split", "Boundary", "Bill of Rs 0",
     ["0", "10", "3"], pp.bill_split,
     bill("₹0.00", "10", "₹0.00", "₹0.00", 0, 0, 0,
          ["3", "Everyone pays ₹0.00"]),
     "all amounts are 0; 0 // 3 = 0 r 0")

case("BS07", "Bill split", "Boundary", "Smallest bill (1 paisa), 100% tip, 3 people",
     ["0.01", "100", "3"], pp.bill_split,
     bill("₹0.01", "100", "₹0.01", "₹0.02", 2, 0, 2,
          ["3", "2 person(s) pay ₹0.01", "1 person(s) pay ₹0.00"]),
     "bill 1p; tip 1x100/100 = 1p; total 2p; 2 // 3 = 0 r 2 -> 2 pay 1p, 1 pays 0p")

case("BS08", "Bill split", "Boundary", "Tip of exactly half a paisa rounds UP",
     ["0.05", "10", "1"], pp.bill_split,
     bill("₹0.05", "10", "₹0.01", "₹0.06", 6, 6, 0,
          ["1", "Everyone pays ₹0.06"]),
     "bill 5p; tip 5x10/100 = 0.5p -> half-up = 1p; total 6p (banker's round() would give 0)")

case("BS09", "Bill split", "Boundary", "Largest bill (Rs 1 crore), 1000 people",
     ["10000000", "10", "1000"], pp.bill_split,
     bill("₹10,000,000.00", "10", "₹1,000,000.00", "₹11,000,000.00",
          1100000000, 1100000, 0, ["1000", "Everyone pays ₹11,000.00"]),
     "bill 1,000,000,000p; tip 10% = 100,000,000p; total 1,100,000,000p; "
     "// 1000 = 1,100,000p = Rs 11,000.00")

case("BS10", "Bill split", "Invalid", "Letters, negative, 150%, nan, 0 people, 2.5 people",
     ["abc", "-50", "1000", "150", "nan", "10", "0", "2.5", "3"], pp.bill_split,
     BILL_H + [E_NUM, E_MONEY, E_PCT, E_PCT, E_PEOPLE, E_WHOLE] + BS1_EXPECTED[1:],
     "each bad answer is refused with its message and asked again; "
     "the final valid answers give the same result as BS01")

case("BS11", "Bill split", "Invalid", "Rs sign and commas accepted; 1001 people and empty answer refused",
     ["₹1,000", "", "1001", "", "3"], pp.bill_split,
     BILL_H + [E_PEOPLE, E_NUM] + BS1_EXPECTED[1:],
     "'₹1,000' is read as 1000; empty tip uses the default 10%; "
     "1001 > 1000 refused; empty people (no default) refused; result = BS01")

# ===== 2. PARTY ORDER (9) ================================================
case("PO01", "Party order", "Typical", "Example B: 17 guests x 3 slices, 8 per pizza, Rs 450",
     ["17", "3", "8", "450"], pp.party_order, PO1_EXPECTED,
     "17x3 = 51 slices; 51/8 = 6.375 -> 7 pizzas; 7x8 = 56, spare 5; "
     "7x45000p = 315000p; 315000 // 17 = 18529")

case("PO02", "Party order", "Typical", "Press Enter for default slices (3 each, 8 per pizza)",
     ["10", "", "", "300"], pp.party_order,
     party(10, 3, 8, 30, 4, 2, "₹300.00", "₹1,200.00", "₹120.00"),
     "10x3 = 30; 30/8 = 3.75 -> 4 pizzas; spare 32-30 = 2; cost 4x300 = 1200; 120000 // 10 = 12000p")

case("PO03", "Party order", "Typical", "Exact fit: 24 slices, 6 per pizza (ceiling stays 4)",
     ["12", "2", "6", "399.50"], pp.party_order,
     party(12, 2, 6, 24, 4, 0, "₹399.50", "₹1,598.00", "₹133.16"),
     "12x2 = 24; 24/6 = 4 exactly -> 4 pizzas, spare 0; 4x39950p = 159800p; 159800 // 12 = 13316")

case("PO04", "Party order", "Boundary", "Smallest order: 1 guest, 1 slice",
     ["1", "1", "8", "100"], pp.party_order,
     party(1, 1, 8, 1, 1, 7, "₹100.00", "₹100.00", "₹100.00"),
     "1 slice needs 1 pizza (1/8 rounds UP); spare 8-1 = 7; cost 100; per guest 100")

case("PO05", "Party order", "Boundary", "One slice over a full pizza count (33 slices)",
     ["11", "3", "8", "250"], pp.party_order,
     party(11, 3, 8, 33, 5, 7, "₹250.00", "₹1,250.00", "₹113.63"),
     "11x3 = 33; 33/8 = 4.125 -> 5 pizzas; spare 40-33 = 7; cost 1250; 125000 // 11 = 11363")

case("PO06", "Party order", "Boundary", "Largest order: 1000 guests, 20 slices each, 20 per pizza",
     ["1000", "20", "20", "100"], pp.party_order,
     party(1000, 20, 20, 20000, 1000, 0, "₹100.00", "₹100,000.00", "₹100.00"),
     "1000x20 = 20000 slices; /20 = 1000 pizzas, spare 0; 1000x100 = 100,000; per guest 100")

case("PO07", "Party order", "Boundary", "Free pizza (price Rs 0)",
     ["5", "2", "8", "0"], pp.party_order,
     party(5, 2, 8, 10, 2, 6, "₹0.00", "₹0.00", "₹0.00"),
     "5x2 = 10; 10/8 = 1.25 -> 2 pizzas; spare 16-10 = 6; all costs 0")

case("PO08", "Party order", "Invalid", "0, negative, letters, 2.5, 21, negative price",
     ["0", "-3", "abc", "17", "2.5", "21", "3", "0", "8", "-1", "450"], pp.party_order,
     PARTY_H[:1] + [E_PEOPLE, E_PEOPLE, E_NUM, E_WHOLE, E_SLICES, E_SLICES, E_MONEY]
     + PO1_EXPECTED[1:],
     "each bad answer refused and re-asked; final valid answers give the same result as PO01")

case("PO09", "Party order", "Invalid", "nan slices, empty price refused, Rs sign accepted",
     ["17", "nan", "3", "", "", "₹450"], pp.party_order,
     PARTY_H[:1] + [E_SLICES, E_NUM] + PO1_EXPECTED[1:],
     "'nan' fails the range check; empty price (no default) refused; "
     "empty slices-per-pizza uses default 8; '₹450' read as 450; result = PO01")

# ===== 3. DISCOUNT (5) ===================================================
case("DI01", "Discount", "Typical", "Rs 2,000 less 15%",
     ["1", "2000", "15"], pp.percentage_helper, D1_EXPECTED,
     "15% of 200000p = 30000p; 200000 - 30000 = 170000p = Rs 1,700")

case("DI02", "Discount", "Typical", "Rs 999.99 less 20% (needs rounding)",
     ["1", "999.99", "20"], pp.percentage_helper,
     PCT_H + ["Discount: ₹999.99 x 20% = ₹200.00 off",
              "You pay : ₹999.99 - ₹200.00 = ₹799.99"],
     "99999 x 20/100 = 19999.8 -> 20000p; 99999 - 20000 = 79999p")

case("DI03", "Discount", "Boundary", "0% discount",
     ["1", "500", "0"], pp.percentage_helper,
     PCT_H + ["Discount: ₹500.00 x 0% = ₹0.00 off",
              "You pay : ₹500.00 - ₹0.00 = ₹500.00"],
     "0% of anything is 0, price unchanged")

case("DI04", "Discount", "Boundary", "100% discount",
     ["1", "500", "100"], pp.percentage_helper,
     PCT_H + ["Discount: ₹500.00 x 100% = ₹500.00 off",
              "You pay : ₹500.00 - ₹500.00 = ₹0.00"],
     "100% of 50000p = 50000p; 50000 - 50000 = 0")

case("DI05", "Discount", "Invalid", "Menu 5; letters, negative price; 101% and nan",
     ["5", "1", "abc", "-100", "2000", "101", "nan", "15"], pp.percentage_helper,
     PCT_H + [E_CHOICE, E_NUM, E_MONEY, E_PCT, E_PCT] + D1_EXPECTED[len(PCT_H):],
     "bad menu choice, bad price and bad rates all refused; result = DI01")

# ===== 4. MARK-UP (5) ====================================================
case("MU01", "Mark-up", "Typical", "Rs 800 plus 25%",
     ["2", "800", "25"], pp.percentage_helper, M1_EXPECTED,
     "25% of 80000p = 20000p; 80000 + 20000 = 100000p = Rs 1,000")

case("MU02", "Mark-up", "Typical", "Rs 249.99 plus 40% (needs rounding)",
     ["2", "249.99", "40"], pp.percentage_helper,
     PCT_H + ["Mark-up      : ₹249.99 x 40% = ₹100.00",
              "Selling price: ₹249.99 + ₹100.00 = ₹349.99"],
     "24999 x 40/100 = 9999.6 -> 10000p; 24999 + 10000 = 34999p")

case("MU03", "Mark-up", "Boundary", "0% mark-up",
     ["2", "800", "0"], pp.percentage_helper,
     PCT_H + ["Mark-up      : ₹800.00 x 0% = ₹0.00",
              "Selling price: ₹800.00 + ₹0.00 = ₹800.00"],
     "0% adds nothing")

case("MU04", "Mark-up", "Boundary", "Maximum 1000% mark-up",
     ["2", "100", "1000"], pp.percentage_helper,
     PCT_H + ["Mark-up      : ₹100.00 x 1000% = ₹1,000.00",
              "Selling price: ₹100.00 + ₹1,000.00 = ₹1,100.00"],
     "1000% of 10000p = 100000p; 10000 + 100000 = 110000p")

case("MU05", "Mark-up", "Invalid", "Menu 0; empty cost; 1000.5% and negative %",
     ["0", "2", "", "₹800", "1000.5", "-5", "25"], pp.percentage_helper,
     PCT_H + [E_CHOICE, E_NUM, E_MARK, E_MARK] + M1_EXPECTED[len(PCT_H):],
     "menu 0 refused; empty cost refused; 1000.5 and -5 outside 0-1000 refused; result = MU01")

# ===== 5. ADD GST (5) ====================================================
case("AG01", "Add GST", "Typical", "Rs 1,000 plus 18% GST",
     ["3", "1000", "18"], pp.percentage_helper, G1_EXPECTED,
     "18% of 100000p = 18000p; 100000 + 18000 = 118000p = Rs 1,180")

case("AG02", "Add GST", "Typical", "Press Enter for default GST (5%)",
     ["3", "2000", ""], pp.percentage_helper,
     PCT_H + ["GST  : ₹2,000.00 x 5% = ₹100.00",
              "Total: ₹2,000.00 + ₹100.00 = ₹2,100.00"],
     "5% of 200000p = 10000p; total 210000p")

case("AG03", "Add GST", "Typical", "Rs 99.99 plus 18% (needs rounding)",
     ["3", "99.99", "18"], pp.percentage_helper,
     PCT_H + ["GST  : ₹99.99 x 18% = ₹18.00",
              "Total: ₹99.99 + ₹18.00 = ₹117.99"],
     "9999 x 18/100 = 1799.82 -> 1800p; 9999 + 1800 = 11799p")

case("AG04", "Add GST", "Boundary", "Price of Rs 0",
     ["3", "0", "18"], pp.percentage_helper,
     PCT_H + ["GST  : ₹0.00 x 18% = ₹0.00",
              "Total: ₹0.00 + ₹0.00 = ₹0.00"],
     "18% of 0 is 0")

case("AG05", "Add GST", "Invalid", "Letters, over-limit price; GST 100.5%",
     ["3", "abc", "10000001", "1000", "100.5", "18"], pp.percentage_helper,
     PCT_H + [E_NUM, E_MONEY, E_PCT] + G1_EXPECTED[len(PCT_H):],
     "letters refused; Rs 10000001 is above the Rs 1 crore limit; 100.5% above 100; result = AG01")

# ===== 6. REVERSE GST (6) ================================================
case("RG01", "Reverse GST", "Typical", "Example C: Rs 1,180 including 18% GST",
     ["4", "1180", "18"], pp.percentage_helper, R1_EXPECTED,
     "118000 x 100 / 118 = 100000p = Rs 1,000; GST = 118000 - 100000 = 18000p = Rs 180")

case("RG02", "Reverse GST", "Typical", "Press Enter for default GST (5%)",
     ["4", "1050", ""], pp.percentage_helper,
     PCT_H + ["Price before GST: ₹1,050.00 x 100 / (100 + 5) = ₹1,000.00",
              "GST inside price: ₹1,050.00 - ₹1,000.00 = ₹50.00"],
     "105000 x 100 / 105 = 100000p; GST = 5000p = Rs 50")

case("RG03", "Reverse GST", "Typical", "Rs 999 including 12% GST (needs rounding)",
     ["4", "999", "12"], pp.percentage_helper,
     PCT_H + ["Price before GST: ₹999.00 x 100 / (100 + 12) = ₹891.96",
              "GST inside price: ₹999.00 - ₹891.96 = ₹107.04"],
     "99900 x 100 / 112 = 89196.43 -> 89196p; GST = 99900 - 89196 = 10704p")

case("RG04", "Reverse GST", "Boundary", "Price of Rs 0",
     ["4", "0", "18"], pp.percentage_helper,
     PCT_H + ["Price before GST: ₹0.00 x 100 / (100 + 18) = ₹0.00",
              "GST inside price: ₹0.00 - ₹0.00 = ₹0.00"],
     "0 stays 0")

case("RG05", "Reverse GST", "Boundary", "0% GST: base equals the price",
     ["4", "500", "0"], pp.percentage_helper,
     PCT_H + ["Price before GST: ₹500.00 x 100 / (100 + 0) = ₹500.00",
              "GST inside price: ₹500.00 - ₹500.00 = ₹0.00"],
     "50000 x 100 / 100 = 50000p; GST = 0")

case("RG06", "Reverse GST", "Invalid", "Letter menu choice, negative price, letters, nan and 101%",
     ["x", "4", "-5", "abc", "1180", "nan", "101", "18"], pp.percentage_helper,
     PCT_H + [E_NUM, E_MONEY, E_NUM, E_PCT, E_PCT] + R1_EXPECTED[len(PCT_H):],
     "every bad answer refused and re-asked; result = RG01")


# ===== 7. FORMATTING (4) =================================================
def f_typical():
    return [f"show(125050) = {pp.show(125050)}", f"show(110000) = {pp.show(110000)}",
            f"show(36667) = {pp.show(36667)}"]


def f_small():
    return [f"show(0) = {pp.show(0)}", f"show(1) = {pp.show(1)}",
            f"show(99) = {pp.show(99)}", f"show(100) = {pp.show(100)}"]


def f_large():
    return [f"show(100000) = {pp.show(100000)}",
            f"show(MAX_MONEY in paise) = {pp.show(pp.MAX_MONEY * pp.PAISE_PER_RUPEE)}"]


def f_convert():
    lines = [f"to_paise(1250.5) = {pp.to_paise(1250.5)}",
             f"to_paise(0.1 + 0.2) = {pp.to_paise(0.1 + 0.2)}"]
    lines += run(lambda: lines_append(pp.ask_money("Amount: ")), ["₹", "₹1,250.50"])
    return lines


def lines_append(value):
    print(f"ask_money('₹1,250.50') = {value}")


case("FM01", "Formatting", "Typical", "Paise shown as rupees with commas and 2 decimals",
     [], f_typical,
     ["show(125050) = ₹1,250.50", "show(110000) = ₹1,100.00", "show(36667) = ₹366.67"],
     "125050p = 1250.50 -> thousands comma; 110000p = 1100.00; 36667p = 366.67")

case("FM02", "Formatting", "Boundary", "Smallest amounts: 0, 1, 99 and 100 paise",
     [], f_small,
     ["show(0) = ₹0.00", "show(1) = ₹0.01", "show(99) = ₹0.99", "show(100) = ₹1.00"],
     "paise / 100 with exactly 2 decimals")

case("FM03", "Formatting", "Boundary", "Largest amount (Rs 1 crore) and a plain thousand",
     [], f_large,
     ["show(100000) = ₹1,000.00", "show(MAX_MONEY in paise) = ₹10,000,000.00"],
     "100000p = 1000.00; 1,000,000,000p = 10,000,000.00 (commas every 3 digits)")

case("FM04", "Formatting", "Invalid", "Rupees to paise despite float error; lone Rs sign refused",
     [], f_convert,
     ["to_paise(1250.5) = 125050", "to_paise(0.1 + 0.2) = 30",
      "  Please type a number (example: 250.50).",
      "ask_money('₹1,250.50') = 125050"],
     "1250.5 x 100 = 125050; 0.1+0.2 = 0.30000000000000004 -> 30p after round(); "
     "'₹' alone is empty -> refused; '₹1,250.50' -> 125050p")


# ===== 8. MENU (1) =======================================================
case("MN01", "Menu", "Typical", "Bad choice, then bill split, then Quit",
     ["7", "1", "1000", "10", "3", "4"], pp.main,
     MENU + ["  Please enter 1, 2, 3 or 4."] + MENU + BS1_EXPECTED + MENU + ["Goodbye!"],
     "'7' refused and menu shown again; '1' runs BS01; '4' prints Goodbye! and ends")


# ---------------------------------------------------------------- runner
def actual_lines(c):
    return c["func"]() if not c["answers"] and c["feature"] == "Formatting" \
        else run(c["func"], c["answers"])


class PartyPlannerTests(unittest.TestCase):
    pass


def _make(c):
    def test(self):
        self.assertEqual(actual_lines(c), c["expected"])
    test.__doc__ = f'{c["id"]} {c["kind"]}: {c["title"]}'
    return test


for _c in CASES:
    setattr(PartyPlannerTests, f"test_{_c['id']}", _make(_c))

if __name__ == "__main__":
    assert len(CASES) == 46, len(CASES)
    unittest.main(verbosity=2)
