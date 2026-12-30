"""Reading the orders."""
from datetime import date

from orders import find_order, load_orders


def test_all_orders_load():
    assert len(load_orders()) == 4


def test_find_one_order():
    asha = find_order("48213")
    assert asha.item == "Phone case"
    assert asha.delivered_on == date(2027, 3, 10)


def test_no_such_order():
    assert find_order("99999") is None
