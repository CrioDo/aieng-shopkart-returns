"""Reading the orders."""
import json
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


ROW = {"order_id": "1", "customer": "Test", "item": "Cotton kurta", "sku": "KU-305",
       "ordered_on": "2027-03-01", "delivered_on": "2027-03-04"}


def _orders_file(tmp_path, row):
    path = tmp_path / "orders.json"
    path.write_text(json.dumps([row]))
    return path


def test_existing_orders_are_not_final_sale():
    assert all(order.final_sale is False for order in load_orders().values())


def test_final_sale_row_loads_as_true(tmp_path):
    orders = load_orders(_orders_file(tmp_path, dict(ROW, final_sale=True)))
    assert orders["1"].final_sale is True


def test_row_without_final_sale_loads_as_false(tmp_path):
    orders = load_orders(_orders_file(tmp_path, ROW))
    assert orders["1"].final_sale is False
