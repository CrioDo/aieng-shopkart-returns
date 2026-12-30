"""What the customer reads."""
from datetime import date

from messages import refund_line, return_reply
from orders import Order, find_order


def test_reply_on_the_way():
    meena = find_order("48529")
    assert return_reply(meena, today=date(2027, 3, 15)).startswith("Your Steel water bottle is on its way.")


def test_reply_yes():
    nisha = find_order("48322")
    assert return_reply(nisha, today=date(2027, 3, 8)).startswith("Yes, you can return your Headphones")


def test_reply_closed():
    nisha = find_order("48322")
    assert return_reply(nisha, today=date(2027, 3, 20)).startswith("Sorry, the return window")


def test_refund_line():
    nisha = find_order("48322")
    assert refund_line(nisha) == "Your refund of Rs 2499 reaches you 3 to 5 working days after the pickup."


def _final_sale_kurta(delivered_on):
    return Order(order_id="90001", customer="Test", item="Cotton kurta", sku="KU-305",
                 ordered_on=date(2027, 3, 1), delivered_on=delivered_on, final_sale=True)


def test_reply_final_sale_delivered():
    reply = return_reply(_final_sale_kurta(date(2027, 3, 4)), today=date(2027, 3, 5))
    assert reply.startswith("Sorry, your Cotton kurta was a final-sale item, so it can't be returned")
    assert "return window" not in reply
    assert "damaged" in reply and "14 March" in reply        # tells the customer about the damage exception


def test_reply_final_sale_damaged_is_yes():
    reply = return_reply(_final_sale_kurta(date(2027, 3, 4)), today=date(2027, 3, 5), damaged=True)
    assert reply.startswith("Yes, you can return your Cotton kurta until 14 March.")


def test_reply_final_sale_after_the_window():
    reply = return_reply(_final_sale_kurta(date(2027, 3, 4)), today=date(2027, 3, 20))
    assert reply.startswith("Sorry, your Cotton kurta was a final-sale item, so it can't be returned")
    assert "damaged" not in reply                             # the damage window has closed too


def test_reply_final_sale_on_the_way():
    reply = return_reply(_final_sale_kurta(None), today=date(2027, 3, 2))
    assert reply.startswith("Your Cotton kurta is on its way.")
    assert "You can return it within" not in reply
    assert "final-sale" in reply and "damaged" in reply
