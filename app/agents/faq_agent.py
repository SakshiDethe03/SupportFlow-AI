from app.tools.faq_tool import search_faq


def faq_agent(state):

    question = state["messages"][-1].content

    faq_context = search_faq.invoke(question)

    # print("\n========== FAQ DEBUG ==========")
    # print("Question:", question)
    # print("FAQ Context:", faq_context)
    # print("Type:", type(faq_context))
    # print("================================\n")

    workflow = state.get("workflow", []).copy()

    if faq_context:
        workflow.append("📚 FAQ Agent → Retrieved FAQ using FAQ Tool")
    else:
        workflow.append("📚 FAQ Agent → No relevant FAQ found")

    return {
        "faq_context": faq_context,
        "workflow": workflow,
    }
