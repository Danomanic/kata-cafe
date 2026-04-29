"""
Reference solution — what a finished solution.py looks like.

For the supervisor's eyes; don't show this to the student until they're
done (or stuck and want a peek).

These are one of many valid implementations. The tests don't care
whether the student mutates the cart or returns a new list, uses a
list comprehension or a for-loop, etc. — only that the behaviour matches.
"""


MENU = {
    "latte": 3.50,
    "cappuccino": 3.50,
    "tea": 2.50,
    "muffin": 2.00,
    "croissant": 2.50,
    "cookie": 1.50,
}


def get_menu():
    return MENU


def add_to_cart(cart, item):
    cart.append(item)
    return cart


def cart_total(cart):
    total = 0
    for item in cart:
        total += MENU[item]
    return total


def format_receipt(cart):
    lines = []
    for item in cart:
        lines.append(f"{item} - £{MENU[item]:.2f}")
    lines.append(f"Total: £{cart_total(cart):.2f}")
    return "\n".join(lines)
