"""
Cafe runner — you don't need to edit this file.

It uses the functions you write in solution.py to run an interactive cafe.
Run it with:  python cafe.py
"""

import solution


def print_menu(menu):
    print("\nMenu:")
    items = list(menu.keys())
    for i, name in enumerate(items, start=1):
        price = menu[name]
        print(f"  {i}. {name} - £{price:.2f}")
    return items


def prompt_item(menu):
    items = print_menu(menu)
    choice = input("\nWhich number? ").strip()
    if not choice.isdigit():
        print("Please type a number.")
        return None
    index = int(choice) - 1
    if index < 0 or index >= len(items):
        print("That number isn't on the menu.")
        return None
    return items[index]


def show_cart(cart):
    if not cart:
        print("\nYour cart is empty.")
        return
    receipt = solution.format_receipt(cart)
    if receipt is None:
        print("\n(format_receipt returned None — implement it to see your receipt.)")
        print(f"Cart contents: {cart}")
        return
    print()
    print(receipt)


def main():
    print("Welcome to the cafe!")

    menu = solution.get_menu()
    if menu is None:
        print("\n(get_menu returned None — go implement it in solution.py and try again.)")
        return

    cart = []

    while True:
        print("\nWhat would you like to do?")
        print("  (a) add an item")
        print("  (v) view cart")
        print("  (o) order (checkout)")
        print("  (q) quit")
        action = input("> ").strip().lower()

        if action == "a":
            item = prompt_item(menu)
            if item is None:
                continue
            new_cart = solution.add_to_cart(cart, item)
            if new_cart is None:
                print("(add_to_cart returned None — implement it to actually add the item.)")
            else:
                cart = new_cart
                print(f"Added {item}.")

        elif action == "v":
            show_cart(cart)

        elif action == "o":
            if not cart:
                print("\nNothing to order — your cart is empty.")
                continue
            show_cart(cart)
            total = solution.cart_total(cart)
            if total is not None:
                print(f"\nThanks! That'll be £{total:.2f}.")
            print("Order placed.")
            cart = []

        elif action == "q":
            print("Goodbye!")
            return

        else:
            print("Type a, v, o, or q.")


if __name__ == "__main__":
    main()
