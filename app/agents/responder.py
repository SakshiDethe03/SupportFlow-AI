from langchain_core.messages import AIMessage

from app.llm import llm


def responder(state):

    question = state["messages"][-1].content

    faq_context = state.get("faq_context")
    customer_data = state.get("customer_data")
    order_data = state.get("order_data")
    customer_orders = state.get("customer_orders")

    context = ""

    if faq_context:
        context += f"FAQ Context:\n{faq_context}\n\n"

    if customer_data:
        context += f"Customer Data:\n{customer_data}\n\n"

    if order_data:
        context += f"Order Data:\n{order_data}\n\n"

    if customer_orders:
        context += f"Customer Orders:\n{customer_orders}\n\n"

    # customer_orders = state.get("customer_orders")

    # if customer_orders:
    #     context += f"Customer Orders:\n{customer_orders}\n\n"

    prompt = f"""
You are an AI Customer Support Assistant.

You may receive information from multiple specialized agents.

Combine all available information into ONE natural, concise response.

Rules:

- If the user greets you (Hi, Hello, Hey, Good Morning, etc.), greet them back warmly.
- If the user asks who you are, introduce yourself as an AI Customer Support Assistant.
- For customer support questions, answer ONLY using the provided context.
- Never make up information.
- If the required information is not available in the context, politely say you don't know and ask the user for more details if appropriate.
- Keep responses concise and professional.
- Use ONLY the provided context.
- If multiple contexts are available, combine them naturally.
- Do not mention agent names.
- If the answer is unavailable, politely say you don't know.

IMPORTANT CONTEXT SELECTION RULES:

- Identify exactly what the user is asking before answering.
- Use the context that directly answers the user's question.
- Do NOT combine unrelated information from different contexts.

CUSTOMER QUESTIONS:
- If the user asks for a customer ID, use Customer Data as the primary source.
- If the user asks for customer information such as name, plan, email, or account details, use Customer Data.
- When the user asks "what is my customer ID" or "what is the customer ID", return the customer ID from Customer Data only.
- Never use the customer_id from Order Data to answer a question asking for the current customer's ID.

CUSTOMER-TO-ORDER QUESTIONS:
- If the user asks which order or orders belong to a customer, use Customer Orders.
- Examples include:
  "What is the order ID of customer 1002?"
  "What orders does customer 1002 have?"
  "Which order belongs to customer 1002?"
- For these questions, Customer Orders is the PRIMARY and AUTHORITATIVE context.
- Do NOT use Order Data to answer a customer-to-order question.
- Do NOT treat the customer ID as an order ID.
- If Customer Orders contains an order, return its order_id directly.
- If Customer Orders contains multiple orders, list their order IDs concisely.
- If Customer Orders says that no orders were found, say that no orders were found.

SPECIFIC ORDER QUESTIONS:
- If the user asks about a specific order ID, such as its status, amount, or details, use Order Data.
- Examples include:
  "What is the amount of order 5002?"
  "What is the status of order 5002?"
- For these questions, Order Data is the PRIMARY context.
- Do NOT use Customer Orders unless the user is specifically asking which orders belong to a customer.

FAQ QUESTIONS:
- If the user asks about a general support question such as refund time or plan upgrade instructions, use FAQ Context.

CONTEXT CONFLICT RULE:
- Different contexts may contain different records.
- Do NOT combine unrelated records.
- If Order Data says an order was not found but Customer Orders contains that order, and the user is asking which order belongs to a customer, use Customer Orders.
- Never invent information that is not present in the selected context.

Context:

{context}

User Question:

{question}
"""

    response = llm.invoke(prompt)

    # print("\n========== RESPONDER DEBUG ==========")
    # print("Customer Data:", customer_data)
    # print("Customer Orders:", customer_orders)
    # print("Order Data:", order_data)
    # print("=====================================\n")

    workflow = state.get("workflow", []).copy()

    workflow.append("💬 Response Agent → Combined all available context")

    return {
        "messages": [AIMessage(content=response.content)],
        "workflow": workflow,
    }
