"""
Your job: implement the four functions below.

Each one has a docstring telling you what it should do and an example
of what it should return. Replace `pass` with your code.

You can run `pytest` to check your work, or run `python cafe.py` to
use your code in an interactive cafe.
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
    """Return the cafe's menu.

    Example:
        >>> get_menu()
        {'latte': 3.5, 'cappuccino': 3.5, 'tea': 2.5, 'muffin': 2.0, ...}
    """
    pass


def add_to_cart(cart, item):
    """Add `item` to `cart` and return the cart.

    The same item can appear more than once (someone might want two lattes).

    Example:
        >>> add_to_cart([], "latte")
        ['latte']
        >>> add_to_cart(["latte"], "muffin")
        ['latte', 'muffin']
    """
    pass


def cart_total(cart):
    """Return the total price of every item in `cart`.

    Look each item's price up in MENU and add them together.
    An empty cart costs 0.

    Example:
        >>> cart_total([])
        0
        >>> cart_total(["latte", "muffin"])
        5.5
    """
    pass


def format_receipt(cart):
    """Return a string showing every item, its price, and the total.

    Format each line like "latte - £3.50" and end with "Total: £5.50".
    Use "\\n" to put each line on its own row.

    Example:
        >>> print(format_receipt(["latte", "muffin"]))
        latte - £3.50
        muffin - £2.00
        Total: £5.50
    """
    pass
