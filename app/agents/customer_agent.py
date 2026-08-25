import re

from app.tools.customer_tool import (
    get_customer_info,
    get_customer_orders,
)


def customer_agent(state):

    question = state["messages"][-1].content

    # --------------------------------------------------
    # Extract customer ID
    # --------------------------------------------------

    match = re.search(
        r"customer\s*id\s*(?:is\s*)?([0-9]{4})",
        question,
        re.IGNORECASE,
    )

    # Support:
    # "customer 1002"
    if not match:
        match = re.search(
            r"customer\s+([0-9]{4})",
            question,
            re.IGNORECASE,
        )

    customer_id = match.group(1) if match else None

    customer = None
    customer_orders = None

    # --------------------------------------------------
    # Retrieve customer information
    # --------------------------------------------------

    if customer_id:

        customer = get_customer_info.invoke({"customer_id": customer_id})

        # --------------------------------------------------
        # Retrieve orders ONLY when requested
        # --------------------------------------------------

        asks_for_orders = bool(
            re.search(
                r"\b(order|orders|purchase|purchases)\b",
                question,
                re.IGNORECASE,
            )
        )

        if asks_for_orders:
            customer_orders = get_customer_orders.invoke({"customer_id": customer_id})

    # --------------------------------------------------
    # Workflow tracking
    # --------------------------------------------------

    workflow = state.get("workflow", []).copy()

    if isinstance(customer, dict):

        workflow.append(
            f"👤 Customer Agent → Retrieved Customer "
            f"{customer_id} using Customer Tool"
        )

    elif customer_id:

        workflow.append(f"👤 Customer Agent → Customer " f"{customer_id} not found")

    else:

        workflow.append("👤 Customer Agent → Customer ID not provided")

    if isinstance(customer_orders, list) and customer_orders:

        workflow.append(
            f"📦 Customer Orders → Retrieved "
            f"{len(customer_orders)} order(s) "
            f"for Customer {customer_id}"
        )

    # --------------------------------------------------
    # Return state
    # --------------------------------------------------

    return {
        "customer_data": customer,
        "customer_orders": customer_orders,
        "last_customer_id": customer_id,
        # Explicitly tells the Response Agent whether
        # the current request contained a customer ID.
        "customer_id_found": bool(customer_id),
        "workflow": workflow,
    }
