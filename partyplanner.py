"""PartyPlanner - restaurant bill and party order calculator (beginner version).

Menu:
  1. Bill split        - bill + tip shared fairly between friends
  2. Party order       - how many pizzas to order and what it costs
  3. Percentage helper - discount, mark-up, add GST, reverse GST

Big idea: money is kept in PAISE (whole numbers), not rupees with decimals.
    1 rupee = 100 paise,  so  Rs 12.50 = 1250 paise.
Whole numbers have no float errors, and they let us use // and % to share
money fairly without losing a single paisa.
"""

RUPEE = "₹"
PAISE_PER_RUPEE = 10 ** 2        # ** is "power of": 10 ** 2 = 100
PERCENT = 100                    # "per cent" means "per hundred"

DEFAULT_TIP = 10                 # tip %, used if you just press Enter
DEFAULT_GST = 5                  # GST %, used if you just press Enter (rates can change!)
DEFAULT_SLICES_PER_PERSON = 3
DEFAULT_SLICES_PER_PIZZA = 8

MAX_MONEY = 10000000             # Rs 1 crore - stops typing mistakes
MAX_PEOPLE = 1000
MAX_SLICES = 20



# Small helper functions: money and rounding

def to_paise(rupees):
    """Rupees -> paise. round() fixes tiny float errors (1250.5 -> 125050)."""
    return round(rupees * PAISE_PER_RUPEE)


def show(paise):
    """Paise -> text with the rupee sign and 2 decimals, e.g. 125050 -> ₹1,250.50"""
    return f"{RUPEE}{paise / PAISE_PER_RUPEE:,.2f}"


def percent_of(paise, rate):
    """Find rate% of an amount, rounded to the nearest paisa.

    Adding 0.5 and then cutting off the decimals (int) rounds .5 UP,
    the way shops do:  499.95 -> 500.45 -> 500
    """
    return int(paise * rate / PERCENT + 0.5)



# Calculation functions (they only calculate - no input or print)

def split_bill(bill, tip_rate, people):
    """Return (tip, total, each, extra) - all money in paise.

    each  = total // people   -> the share everyone pays at least
    extra = total % people    -> paise left over; that many people pay 1 paisa more
    """
    tip = percent_of(bill, tip_rate)
    total = bill + tip
    each = total // people
    extra = total % people
    return tip, total, each, extra


def pizzas_needed(guests, slices_each, slices_per_pizza):
    """Return (slices_needed, pizzas, spare_slices).

    CEILING TRICK: // rounds DOWN, but we must round UP (we cannot buy
    0.75 of a pizza). Put a minus sign before and after the division:
        -(-30 // 8)  ->  -(-4)  ->  4        (30 / 8 = 3.75, rounded up)
        -(-32 // 8)  ->  -(-4)  ->  4        (32 / 8 = 4 exactly, stays 4)
    """
    slices_needed = guests * slices_each
    pizzas = -(-slices_needed // slices_per_pizza)
    spare = pizzas * slices_per_pizza - slices_needed
    return slices_needed, pizzas, spare


def add_percent(amount, rate):
    """Used for mark-up and for adding GST. Returns (extra, new_amount)."""
    extra = percent_of(amount, rate)
    return extra, amount + extra


def take_percent(amount, rate):
    """Used for discounts. Returns (discount, new_amount)."""
    discount = percent_of(amount, rate)
    return discount, amount - discount


def reverse_gst(price_with_gst, rate):
    """Price already includes GST -> find (price_before_gst, gst_amount).

    price_with_gst = base * (100 + rate) / 100
    so    base     = price_with_gst * 100 / (100 + rate)
    (Not "rate% of the final price" - GST was charged on the base price.)
    """
    base = int(price_with_gst * PERCENT / (PERCENT + rate) + 0.5)
    gst = price_with_gst - base
    return base, gst



# Input functions: keep asking until the answer is valid

def ask_number(question, low, high, default=None):
    """Ask for a number between low and high. Repeats until it is valid."""
    while True:
        text = input(question).strip().replace(",", "").replace(RUPEE, "")
        if text == "" and default is not None:
            return default
        try:
            value = float(text)
        except ValueError:
            print("  Please type a number (example: 250.50).")
            continue
        # NaN fails this check too, so it is rejected automatically
        if low <= value <= high:
            return value
        print(f"  Please enter a number from {low} to {high}.")


def ask_whole(question, low, high, default=None):
    """Ask for a whole number (no decimals) between low and high."""
    while True:
        value = ask_number(question, low, high, default)
        if value == int(value):
            return int(value)
        print("  Please enter a whole number.")


def ask_money(question):
    """Ask for an amount in rupees; returns it in paise."""
    rupees = ask_number(question, 0, MAX_MONEY)
    return to_paise(rupees)



# The three menu options

def bill_split():
    print("\n--- Bill split ---")
    bill = ask_money(f"Bill amount ({RUPEE}): ")
    tip_rate = ask_number(f"Tip % [{DEFAULT_TIP}]: ", 0, 100, DEFAULT_TIP)
    people = ask_whole("Number of people: ", 1, MAX_PEOPLE)

    tip, total, each, extra = split_bill(bill, tip_rate, people)

    print()
    print(f"Bill          : {show(bill)}")
    print(f"Tip ({tip_rate:g}%)".ljust(14) + f": {show(tip)}")
    print(f"Total to pay  : {show(total)}")
    print(f"{total} paise // {people} = {each} paise each")
    print(f"{total} paise %  {people} = {extra} paise left over")
    if extra == 0:
        print(f"Everyone pays {show(each)}")
    else:
        print(f"{extra} person(s) pay {show(each + 1)}")
        print(f"{people - extra} person(s) pay {show(each)}")


def party_order():
    print("\n--- Party order (pizza) ---")
    guests = ask_whole("Number of guests: ", 1, MAX_PEOPLE)
    slices_each = ask_whole(f"Slices per guest [{DEFAULT_SLICES_PER_PERSON}]: ",
                            1, MAX_SLICES, DEFAULT_SLICES_PER_PERSON)
    slices_per_pizza = ask_whole(f"Slices per pizza [{DEFAULT_SLICES_PER_PIZZA}]: ",
                                 1, MAX_SLICES, DEFAULT_SLICES_PER_PIZZA)
    price = ask_money(f"Price of one pizza ({RUPEE}): ")

    needed, pizzas, spare = pizzas_needed(guests, slices_each, slices_per_pizza)
    cost = pizzas * price
    per_guest = cost // guests          # cost per guest (whole paise)

    print()
    print(f"Slices needed  : {guests} x {slices_each} = {needed}")
    print(f"Pizzas to order: {needed} / {slices_per_pizza} rounded UP = {pizzas}")
    print(f"Spare slices   : {spare}")
    print(f"Total cost     : {pizzas} x {show(price)} = {show(cost)}")
    print(f"Cost per guest : about {show(per_guest)}")


def percentage_helper():
    print("\n--- Percentage helper ---")
    print("1. Discount")
    print("2. Mark-up")
    print("3. Add GST")
    print("4. Reverse GST (price already includes GST)")
    choice = ask_whole("Choose 1-4: ", 1, 4)
    print()

    if choice == 1:
        price = ask_money(f"Price ({RUPEE}): ")
        rate = ask_number("Discount %: ", 0, 100)
        discount, final = take_percent(price, rate)
        print(f"Discount: {show(price)} x {rate:g}% = {show(discount)} off")
        print(f"You pay : {show(price)} - {show(discount)} = {show(final)}")
    elif choice == 2:
        cost = ask_money(f"Cost price ({RUPEE}): ")
        rate = ask_number("Mark-up %: ", 0, 1000)
        extra, selling = add_percent(cost, rate)
        print(f"Mark-up      : {show(cost)} x {rate:g}% = {show(extra)}")
        print(f"Selling price: {show(cost)} + {show(extra)} = {show(selling)}")
    elif choice == 3:
        price = ask_money(f"Price before GST ({RUPEE}): ")
        rate = ask_number(f"GST % [{DEFAULT_GST}]: ", 0, 100, DEFAULT_GST)
        gst, total = add_percent(price, rate)
        print(f"GST  : {show(price)} x {rate:g}% = {show(gst)}")
        print(f"Total: {show(price)} + {show(gst)} = {show(total)}")
    else:
        price = ask_money(f"Price including GST ({RUPEE}): ")
        rate = ask_number(f"GST % [{DEFAULT_GST}]: ", 0, 100, DEFAULT_GST)
        base, gst = reverse_gst(price, rate)
        print(f"Price before GST: {show(price)} x 100 / (100 + {rate:g}) = {show(base)}")
        print(f"GST inside price: {show(price)} - {show(base)} = {show(gst)}")



# Main menu

def main():
    while True:
        print("\n===== PartyPlanner =====")
        print("1. Split a restaurant bill (with tip)")
        print("2. Plan a party pizza order")
        print("3. Percentage helper (discount / mark-up / GST)")
        print("4. Quit")
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            bill_split()
        elif choice == "2":
            party_order()
        elif choice == "3":
            percentage_helper()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("  Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
