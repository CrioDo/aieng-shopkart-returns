"""ShopKart's return rule: an item can be returned within 10 days of delivery.

A final-sale item can't be returned because the customer changed their mind. If it arrives damaged, it can still be
returned within 10 days of delivery, like any other item.
"""
from datetime import timedelta

RETURN_DAYS = 10


def last_return_day(order):
    """The last day the customer can start a return."""
    return order.delivered_on + timedelta(days=RETURN_DAYS)


def can_return(order, today, damaged=False):
    """True if the customer can still start a return today.

    damaged: the item arrived damaged. Only this lets a final-sale item be returned.
    """
    if order.delivered_on is None:          # not delivered yet: there is nothing to return
        return False
    if order.final_sale and not damaged:    # final sale: no change-of-mind returns
        return False
    return today <= last_return_day(order)
