# Cafe Kata

You're going to build a tiny cafe ordering system. The framework is
already done — you just need to implement four functions in `solution.py`.

## Setup

You need Python 3 and pytest. If pytest isn't installed:

```
pip install pytest
```

## How to work on it

Open `solution.py`. There are four functions, each with `pass` as a
placeholder and a docstring telling you what to do.

Replace `pass` with real code, one function at a time.

### Two ways to check your work

**Run the tests:**

```
pytest
```

You'll see one line per test — green dots for passing, red `F`s for
failing. Your goal is all green.

**Run the cafe:**

```
python cafe.py
```

This is the actual interactive cafe. As you implement more functions,
more of it starts working. You can run this any time, even with some
functions still unfinished.

## The four functions

1. `get_menu()` — return the menu (the easiest one, start here)
2. `add_to_cart(cart, item)` — add an item to the cart
3. `cart_total(cart)` — work out how much the cart costs
4. `format_receipt(cart)` — build a nice printout of the order

Each has an example in its docstring showing exactly what it should
return.

## If you finish early

Try one of these:

- Add a `remove_from_cart(cart, item)` function and wire it into `cafe.py`.
- Add a discount: 10% off if the order is over £10.
- Save each completed order to a file called `orders.txt`.
- Add a new menu item and a test for it.
