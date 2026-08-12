from langchain.tools import tool

from app.database.queries import get_order


@tool
def get_order_info(order_id: str):
    """
    Retrieve order details using an order ID.
    """

    order = get_order(order_id)

    if order:
        return order

    return "Order not found."
