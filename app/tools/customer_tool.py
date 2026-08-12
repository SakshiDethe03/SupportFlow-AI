from langchain.tools import tool

from app.database.queries import (
    get_customer,
    get_orders_by_customer,
)


@tool
def get_customer_info(customer_id: str):
    """
    Retrieve customer details using a customer ID.
    """

    customer = get_customer(customer_id)

    if customer:
        return customer

    return "Customer not found."


@tool
def get_customer_orders(customer_id: str):
    """
    Retrieve all orders associated with a customer ID.
    """

    orders = get_orders_by_customer(customer_id)

    if orders:
        return orders

    return "No orders found for this customer."
