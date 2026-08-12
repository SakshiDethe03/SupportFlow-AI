from app.agents.faq_agent import faq_agent
from app.agents.order_agent import order_agent
from app.agents.customer_agent import customer_agent


def multi_router(state):

    routes = state.get("route", [])

    updated_state = {"workflow": state.get("workflow", []).copy()}

    if "FAQ" in routes:
        result = faq_agent(state)

        updated_state["faq_context"] = result.get("faq_context")

        updated_state["workflow"].extend(
            result.get("workflow", [])[len(updated_state["workflow"]) :]
        )

    if "ORDER" in routes:
        result = order_agent(state)

        updated_state["order_data"] = result.get("order_data")
        updated_state["last_order_id"] = result.get("last_order_id")

        updated_state["workflow"].extend(
            result.get("workflow", [])[len(updated_state["workflow"]) :]
        )

    if "CUSTOMER" in routes:
        result = customer_agent(state)

        updated_state["customer_data"] = result.get("customer_data")
        updated_state["customer_orders"] = result.get("customer_orders")
        updated_state["last_customer_id"] = result.get("last_customer_id")

        updated_state["workflow"].extend(
            result.get("workflow", [])[len(updated_state["workflow"]) :]
        )

    return updated_state
