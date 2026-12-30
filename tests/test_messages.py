"""What the customer reads."""
from datetime import date

from messages import refund_line, return_reply
from orders import find_order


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
