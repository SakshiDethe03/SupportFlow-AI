import re

from app.tools.customer_tool import (
    get_customer_info,
    get_customer_orders,
)


def customer_agent(state):

    question = state["messages"][-1].content

    # Look specifically for a customer ID
    match = re.search(
        r"customer\s*id\s*(?:is\s*)?([0-9]{4})",
        question,
        re.IGNORECASE,
    )

    # Use previous customer ID if no new ID is mentioned
    if match:
        customer_id = match.group(1)
    else:
        customer_id = state.get("last_customer_id")

    customer = None
    customer_orders = None

    if customer_id:

        # Get customer information
        customer = get_customer_info.invoke({"customer_id": customer_id})

        # Get orders belonging to this customer
        customer_orders = get_customer_orders.invoke({"customer_id": customer_id})

    workflow = state.get("workflow", []).copy()

    # Customer information
    if isinstance(customer, dict):
        workflow.append(
            f"👤 Customer Agent → Retrieved Customer {customer_id} using Customer Tool"
        )
    else:
        workflow.append(f"👤 Customer Agent → Customer {customer_id} not found")

    # Customer orders
    if isinstance(customer_orders, list) and customer_orders:
        workflow.append(
            f"📦 Customer Orders → Retrieved "
            f"{len(customer_orders)} order(s) for Customer {customer_id}"
        )
    elif customer_id:
        workflow.append(
            f"📦 Customer Orders → No orders found for Customer {customer_id}"
        )

    return {
        "customer_data": customer,
        "customer_orders": customer_orders,
        "last_customer_id": customer_id,
        "workflow": workflow,
    }
