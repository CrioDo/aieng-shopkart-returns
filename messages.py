"""The text a customer sees when they ask about a return."""
from catalog import price
from returns import RETURN_DAYS, can_return, last_return_day


def return_reply(order, today, damaged=False):
    """The answer to "Can I return this?" for one order. damaged: the customer says it arrived damaged."""
    if order.delivered_on is None:
        if order.final_sale:
            return (f"Your {order.item} is on its way. It is a final-sale item, so it can only be returned "
                    f"if it arrives damaged, within {RETURN_DAYS} days of delivery.")
        return f"Your {order.item} is on its way. You can return it within {RETURN_DAYS} days of delivery."
    if can_return(order, today, damaged):
        return (f"Yes, you can return your {order.item} until {last_return_day(order):%d %B}. "
                f"Start the return from My Orders.")
    if order.final_sale and not damaged:
        reply = f"Sorry, your {order.item} was a final-sale item, so it can't be returned."
        if today <= last_return_day(order):
            reply += f" If it arrived damaged, you can still return it until {last_return_day(order):%d %B}."
        return reply
    return f"Sorry, the return window for your {order.item} closed on {last_return_day(order):%d %B}."


def refund_line(order):
    """What we say about the money, once a return is picked up."""
    return f"Your refund of Rs {price(order.sku)} reaches you 3 to 5 working days after the pickup."
