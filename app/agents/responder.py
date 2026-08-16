from langchain_core.messages import AIMessage, HumanMessage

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

    context = ""

    if faq_context:
        context += f"FAQ Context:\n{faq_context}\n\n"

    if customer_data:
        context += f"Customer Data:\n{customer_data}\n\n"

    if order_data:
        context += f"Order Data:\n{order_data}\n\n"

    if customer_orders:
        context += f"Customer Orders:\n{customer_orders}\n\n"

    # --------------------------------------------------
    # Response Prompt
    # --------------------------------------------------

    prompt = f"""
You are an AI Customer Support Assistant.

You may receive information from multiple specialized agents.

Answer the user's latest question clearly, naturally, and concisely.

GENERAL RULES:

- If the user greets you, greet them warmly.
- If the user asks who you are, introduce yourself as an AI Customer Support Assistant.
- Never make up customer or order information.
- For customer support questions, use only the retrieved context.
- Do not mention internal agent names.
- Keep responses concise and professional.

CONTEXT SELECTION:

- Identify exactly what the user is asking.
- Use only the context that directly answers the question.
- Do not combine unrelated customer, order, or FAQ information.

CUSTOMER QUESTIONS:

- Customer ID → use Customer Data.
- Customer name, email, plan, status, or account information → use Customer Data.
- Never use Order Data to answer a customer-information question.

CUSTOMER-TO-ORDER QUESTIONS:

- If the user asks which order belongs to a customer,
  use Customer Orders.
- Examples:
  "What is the order ID of customer 1002?"
  "What orders does customer 1002 have?"
- Customer Orders is authoritative for these questions.

ORDER QUESTIONS:

- If the user asks about a specific order ID,
  use Order Data.
- Examples:
  "Where is order 5002?"
  "What is the status of order 5002?"
  "What is the amount of order 5002?"

FAQ QUESTIONS:

- General support questions such as refund time or
  plan-related procedures should use FAQ Context.

CONVERSATION MEMORY:

The previous conversation is provided below.

Use it only when the current question clearly refers
to something previously discussed.

Conversation:

{conversation_history}

RETRIEVED SUPPORT CONTEXT:

{context}

LATEST USER QUESTION:

{question}
"""

    response = llm.invoke(prompt)

    # --------------------------------------------------
    # Workflow
    # --------------------------------------------------

    workflow = state.get("workflow", []).copy()

    workflow.append("💬 Response Agent → Generated response using conversation context")

    return {
        "messages": [AIMessage(content=response.content)],
        "workflow": workflow,
    }
