# pip install langgraph langchain langsmith openevals agentevals python-dotenv

# OPENAI_API_KEY="your-openai-api-key"
# LANGSMITH_API_KEY="your-langsmith-api-key"
# LANGSMITH_TRACING="true"
# LANGSMITH_PROJECT="langgraph-evaluation-demo"


from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama


# Define agent state
class AgentState(TypedDict):
    question: str
    context: str
    answer: str


# Sample knowledge base
KNOWLEDGE_BASE = {
    "refund": "Customers can request a refund within 30 days of purchase.",
    "shipping": "Standard shipping takes 3-5 business days.",
    "support": "Customer support is available 24/7."
}

llm = ChatOllama(model="llama3.2", temperature=0)


def retrieve_context(state: AgentState):
    question = state["question"].lower()

    if "refund" in question:
        context = KNOWLEDGE_BASE["refund"]
    elif "shipping" in question:
        context = KNOWLEDGE_BASE["shipping"]
    elif "support" in question:
        context = KNOWLEDGE_BASE["support"]
    else:
        context = "No relevant information found."

    return {"context": context}


def generate_answer(state: AgentState):
    prompt = f"""
    Answer the customer question using only the context.

    Context: {state['context']}

    Question: {state['question']}

    If the context does not contain the answer,
    clearly state that you don't know.
    """

    response = llm.invoke(prompt)

    return {"answer": response.content}


# Build LangGraph
builder = StateGraph(AgentState)

builder.add_node("retrieve", retrieve_context)
builder.add_node("generate", generate_answer)

builder.add_edge(START, "retrieve")
builder.add_edge("retrieve", "generate")
builder.add_edge("generate", END)

agent = builder.compile()


def run_agent(inputs: dict):
    result = agent.invoke({
        "question": inputs["question"],
        "context": "",
        "answer": ""
    })

    return {
        "answer": result["answer"],
        "context": result["context"]
    }


if __name__ == "__main__":
    print(run_agent({
        "question": "What is the refund policy?"
    }))
