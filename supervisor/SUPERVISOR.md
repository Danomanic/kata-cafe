# Supervisor Guide

A walkthrough for running this 1-hour kata with a 16-year-old who may
never have coded before. Read this once before the session.

> **Layout note:** this file and `solution_reference.py` live in
> `supervisor/`, kept out of the student's way. All other files
> (`solution.py`, `cafe.py`, `test_solution.py`, `README.md`) are
> in the parent `cafe/` folder. Run `pytest` and `python3 cafe.py`
> from the parent folder, not this one.

## Before they arrive (5 min)

Run these to make sure their machine is ready:

```
python3 --version          # 3.8+ is fine
python3 -m pip install pytest
python3 -m pytest -q       # should show 10 failing tests
python3 cafe.py            # should print a friendly "implement get_menu" hint, then exit cleanly
```

Open `solution.py`, `test_solution.py`, and a terminal side-by-side in
their editor. Have `README.md` open in a preview pane if possible.

Keep `solution_reference.py` closed — only show it after they're done,
and only if you want to.

## Suggested pacing

| Time        | Stage                       | Goal                                          |
|-------------|-----------------------------|-----------------------------------------------|
| 0:00–0:10   | Setup + orientation         | They know how to run pytest and read a fail   |
| 0:10–0:18   | `get_menu`                  | First green test — confidence boost           |
| 0:18–0:33   | `add_to_cart`               | Functions take arguments and return values    |
| 0:33–0:50   | `cart_total`                | Loops + dict lookup (the hard one)            |
| 0:50–0:58   | `format_receipt`            | F-strings, joining lines                      |
| 0:58–1:00   | Order something on the CLI  | Victory lap                                   |

If they're slower than this, **drop `format_receipt` and go straight
to the CLI after `cart_total`** — they can still place an order, the
runner falls back to listing the cart contents. Finishing is more
important than completing.

## Opening the session (5 min)

Frame the task in plain language:

> "There's a cafe app that's almost done. Four functions are missing.
> You're going to write them. Every time you get one right, more of
> the cafe works."

Then show — don't tell:

1. Run `pytest`. Point at the 10 red `F`s. "Your job is to turn these green."
2. Run `python3 cafe.py`. Show how it bails politely with "go implement get_menu". "Your job is also to get this working all the way through."
3. Open `solution.py`. Point at one function. Explain three things only:
   - `def name(args):` defines a function
   - `return X` sends a value back
   - `pass` means "do nothing yet" — they'll replace it

That's the whole vocabulary they need to start.

## Function-by-function notes

### `get_menu` — the warm-up

The whole answer is `return MENU`. The constant is right there above
the function. They should solve this in 1–2 minutes.

If they stall:
- "What's `MENU` at the top of the file?"
- "How do we send something back out of a function?"

This one exists to get them a green test fast. Don't let them spend
more than 5 minutes here.

### `add_to_cart` — lists

Two valid approaches:
- Mutate: `cart.append(item); return cart`
- New list: `return cart + [item]`

Either passes the tests. Most beginners reach for `.append`.

**The most common bug here is forgetting `return`.** They'll write
`cart.append(item)`, run pytest, and see "expected `['latte']` but got
`None`". When they do, ask them to read the error out loud — the word
`None` is the clue.

If they don't know what a list is, type this in a Python REPL with
them:
```
>>> cart = []
>>> cart.append("latte")
>>> cart
['latte']
```

### `cart_total` — the chewy one

This is the hardest function. It needs two ideas at once:
- Loop over each item in the cart
- Look its price up in `MENU`

A common first try is `sum(cart)` — that fails because the cart holds
strings, not numbers. Don't tell them; let them see the error and
work out why.

**Socratic questions that work well:**
- "We want the total price. Where do prices live?"
- "If I gave you `cart = ['latte', 'muffin']`, how would you write down
  the total on paper?"
- "How do we look up the price of `'latte'` in `MENU`?" (They need to
  discover `MENU['latte']`.)

Once they can compute the price of one item, the leap to a loop is
the next teaching moment. Show the syntax explicitly:

```python
total = 0
for item in cart:
    total += MENU[item]
return total
```

**Common bug: returning inside the loop.** If they put `return` on the
same indent as `total += ...`, the function exits after the first item.
The `cart_total_counts_duplicates` test catches this — point at the
indentation when it fails.

### `format_receipt` — strings

Two new things here: f-strings and joining lines.

If they don't know f-strings, show them:
```python
price = 3.5
f"latte - £{price:.2f}"   # 'latte - £3.50'
```

The `:.2f` is "show 2 decimal places". They'll need it for the test
that checks `"5.50"` is in the receipt — without it they get `5.5`.

The tests are forgiving here — they only check that item names and
the total appear *somewhere* in the string. The student can format it
however they like.

## When to step in vs hold back

- **Stuck for 2 minutes with no progress** → step in
- **Frustrated body language** → step in immediately, this is meant to be fun
- **A new error message** → ask them to read it aloud first; pytest's failure output is genuinely informative
- **Syntax error** → just point at the line and the misplaced character. Don't lecture.
- **Working but slowly** → leave them alone

The goal is for them to leave the session having *finished something*
and feeling capable, not having understood Python deeply.

## Questions that teach

- "What does the test expect to see?"
- "What does your function return right now? Stick a `print(cart)` in
  and run it again."
- "Read this error to me — what does it think is wrong?"
- "What's the smallest change that would move you forward?"
- "Can you do it for one item first, before you try the whole list?"

## Wrap-up (last 5 min)

- Run `python3 cafe.py` together. Add a latte, view the cart, place
  the order. This is the moment all the tests pay off.
- Optionally show `solution_reference.py`: "Here's one way someone
  else might have written it. Not *the* right answer — yours works
  too." This avoids implying their solution is wrong if it differs.
- Ask: "What was the trickiest part?" — gets them reflecting and is
  also useful feedback for you.

## If they finish early

Pick from the README's stretch list. The most natural next step is
`remove_from_cart` — they can copy the shape of `add_to_cart`, write
their own test for it, then wire it into `cafe.py` (a new action
letter in the action loop around `cafe.py:62`).

A capable student can also tackle "10% discount over £10" — it
introduces an `if` statement, which they haven't met yet.

## Bail-outs if something goes wrong

- **`pip install pytest` fails:** skip tests entirely. Use only the
  CLI for feedback — it gives visible progress as each function comes
  online. Less rigorous but still works.
- **They can't read syntax errors yet:** pair-program. You type, they
  direct. They'll absorb more than you'd guess from watching.
- **They cruise through everything in 30 minutes:** open-ended pivot —
  "redesign the receipt to look as nice as possible" or "add a loyalty
  card: every 5th coffee is free". Capable kids thrive on ambiguity.

## Things to avoid

- Don't type code into their editor. Dictate or point.
- Don't explain concepts they haven't hit yet — wait until the error
  forces the conversation.
- Don't apologise for the kata being small. One hour is one hour;
  finishing four functions is a real achievement for a first-timer.
