from langchain_core.messages import AIMessage, HumanMessage
from app.prompts.responder_prompt import RESPONDER_PROMPT
from app.llm import llm


def responder(state):

    messages = state["messages"]

    # Current question
    question = messages[-1].content

    # --------------------------------------------------
    # Conversation Memory
    # --------------------------------------------------

    conversation_history = ""

    for message in messages[:-1]:

        if isinstance(message, HumanMessage):
            conversation_history += f"User: {message.content}\n"

        elif isinstance(message, AIMessage):
            conversation_history += f"Assistant: {message.content}\n"

    # --------------------------------------------------
    # Retrieved Context
    # --------------------------------------------------

    faq_context = state.get("faq_context")
    customer_data = state.get("customer_data")
    order_data = state.get("order_data")
    customer_orders = state.get("customer_orders")
    customer_id_found = state.get("customer_id_found", False)
    route = state.get("route", [])

    context = ""

    if faq_context:
        context += f"FAQ Context:\n{faq_context}\n\n"

    if customer_data:
        context += f"Customer Data:\n{customer_data}\n\n"

    if order_data:
        context += f"Order Data:\n{order_data}\n\n"

    if customer_orders:
        context += f"Customer Orders:\n{customer_orders}\n\n"

    if customer_id_found:
        context += "Customer ID was provided in the current request.\n\n"
    else:
        context += "No customer ID was provided in the current request.\n\n"

    prompt = RESPONDER_PROMPT.format(
        conversation_history=conversation_history,
        context=context,
        question=question,
    )

    response = llm.invoke(prompt)

    # --------------------------------------------------
    # Workflow
    # --------------------------------------------------

    workflow = state.get("workflow", []).copy()

    workflow.append("💬 Response Agent → Generated grounded response")

    return {
        "messages": [AIMessage(content=response.content)],
        "workflow": workflow,
    }
