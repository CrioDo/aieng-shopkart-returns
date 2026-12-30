"""The return rule: 10 days from delivery."""
from datetime import date

from orders import Order, find_order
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


# Final sale: no return because the customer changed their mind, but an item that arrives damaged can still be
# returned within the usual 10 days of delivery (rule from Kabir, support lead).
def _kurta(delivered_on, final_sale):
    return Order(order_id="90001", customer="Test", item="Cotton kurta", sku="KU-305",
                 ordered_on=date(2027, 3, 1), delivered_on=delivered_on, final_sale=final_sale)


FINAL_SALE_KURTA = _kurta(date(2027, 3, 4), final_sale=True)       # last return day: 14 March
NORMAL_KURTA = _kurta(date(2027, 3, 4), final_sale=False)
FINAL_SALE_ON_THE_WAY = _kurta(None, final_sale=True)


def test_final_sale_no_return_the_day_after_delivery():
    assert not can_return(FINAL_SALE_KURTA, today=date(2027, 3, 5))


def test_final_sale_no_return_on_the_last_day():
    assert not can_return(FINAL_SALE_KURTA, today=date(2027, 3, 14))


def test_final_sale_no_return_before_delivery():
    assert not can_return(FINAL_SALE_ON_THE_WAY, today=date(2027, 3, 5))
    assert not can_return(FINAL_SALE_ON_THE_WAY, today=date(2027, 3, 5), damaged=True)


def test_normal_item_still_returnable_side_by_side():
    assert can_return(NORMAL_KURTA, today=date(2027, 3, 5))
    assert not can_return(FINAL_SALE_KURTA, today=date(2027, 3, 5))


def test_final_sale_damaged_can_return_inside_the_window():
    assert can_return(FINAL_SALE_KURTA, today=date(2027, 3, 5), damaged=True)


def test_final_sale_damaged_can_return_on_the_last_day():
    assert can_return(FINAL_SALE_KURTA, today=date(2027, 3, 14), damaged=True)


def test_final_sale_damaged_no_return_after_the_window():
    assert not can_return(FINAL_SALE_KURTA, today=date(2027, 3, 15), damaged=True)


def test_damaged_normal_item_follows_the_usual_window():
    assert can_return(NORMAL_KURTA, today=date(2027, 3, 14), damaged=True)
    assert not can_return(NORMAL_KURTA, today=date(2027, 3, 15), damaged=True)
