"""
Tests for solution.py. Run them with:  pytest

Each test checks one thing your code should do. When a test passes it's
green; when it fails it's red. Aim for all green!
"""

from solution import get_menu, add_to_cart, cart_total, format_receipt


# --- get_menu -----------------------------------------------------------

def test_get_menu_returns_a_dict():
    menu = get_menu()
    assert isinstance(menu, dict)


def test_get_menu_includes_a_latte():
    menu = get_menu()
    assert "latte" in menu


# --- add_to_cart --------------------------------------------------------

def test_add_to_cart_to_empty_cart():
    assert add_to_cart([], "latte") == ["latte"]


def test_add_to_cart_appends_to_existing_cart():
    assert add_to_cart(["latte"], "muffin") == ["latte", "muffin"]


def test_add_to_cart_allows_duplicates():
    assert add_to_cart(["latte"], "latte") == ["latte", "latte"]


# --- cart_total ---------------------------------------------------------

def test_cart_total_of_empty_cart_is_zero():
    assert cart_total([]) == 0


def test_cart_total_sums_prices():
    assert cart_total(["latte", "muffin"]) == 5.50


def test_cart_total_counts_duplicates():
    assert cart_total(["latte", "latte"]) == 7.00


# --- format_receipt -----------------------------------------------------

def test_format_receipt_lists_each_item():
    receipt = format_receipt(["latte", "muffin"])
    assert "latte" in receipt
    assert "muffin" in receipt


def test_format_receipt_shows_total():
    receipt = format_receipt(["latte", "muffin"])
    assert "5.50" in receipt
