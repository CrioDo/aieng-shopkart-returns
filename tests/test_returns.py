"""The return rule: 10 days from delivery."""
from datetime import date

from orders import find_order
from returns import can_return


def test_return_inside_the_window():
    nisha = find_order("48322")                   # delivered on 4 March
    assert can_return(nisha, today=date(2027, 3, 10))


def test_return_after_the_window():
    nisha = find_order("48322")
    assert not can_return(nisha, today=date(2027, 3, 20))


def test_no_return_before_delivery():
    meena = find_order("48529")                   # still on its way
    assert not can_return(meena, today=date(2027, 3, 15))


def test_asha_late_delivery_can_return():
    asha = find_order("48213")                    # ordered on 3 March, delivered on 10 March, four days late
    assert can_return(asha, today=date(2027, 3, 15))
