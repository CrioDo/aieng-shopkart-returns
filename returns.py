"""ShopKart's return rule: an item can be returned within 10 days of delivery."""
from datetime import timedelta

RETURN_DAYS = 10


def last_return_day(order):
    """The last day the customer can start a return."""
    return order.delivered_on + timedelta(days=RETURN_DAYS)


def can_return(order, today):
    """True if the customer can still start a return today."""
    if order.delivered_on is None:          # not delivered yet: there is nothing to return
        return False
    return today <= last_return_day(order)
