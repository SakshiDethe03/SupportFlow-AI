import re

from app.tools.order_tool import get_order_info


def order_agent(state):

    question = state["messages"][-1].content

    # Look specifically for an ORDER ID
    match = re.search(
        r"order\s*(?:id)?\s*(?:is\s*)?([0-9]{4})",
        question,
        re.IGNORECASE,
    )

    if match:
        order_id = match.group(1)
    else:
        order_id = state.get("last_order_id")

    order = None

    if order_id:
        order = get_order_info.invoke({"order_id": order_id})

    workflow = state.get("workflow", []).copy()

    if isinstance(order, dict):
        workflow.append(f"📦 Order Agent → Retrieved Order {order_id} using Order Tool")
    else:
        workflow.append("📦 Order Agent → Order not found")

    return {
        "order_data": order,
        "last_order_id": order_id,
        "workflow": workflow,
    }
