
# Technique 2: LLM based coordinator

from typing import Literal
from pydantic import BaseModel, Field
from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2")

class RoutingDecision(BaseModel):
    agent: Literal[
        "accounts",
        "transactions",
        "services",
        "fallback"
    ] = Field(description="Agent best suited for the request")

    reasoning: str = Field(
        description="Brief explanation for selecting this agent"
    )

router_llm = llm.with_structured_output(RoutingDecision)


def llm_based_coordinator(state):

    user_query = state["messages"][-1]['content'].content.lower()


    prompt = f"""
    You are an intelligent coordinator.

    Available agents:

    1. accounts: Account details, balance enquiry.
    2. services: Cheque book issue, FD opening.
    3. fallback: If no matching agent found.

    User request:
    {user_query}

    Note: if user asks for account details then select accounts agent only.
    Select the most appropriate agent.
    """
    print(f'LLM Routing prompt: {prompt}')
    decision = router_llm.invoke(prompt)
    print(f'LLM Routing decision: {decision}')
    return {
        "selected_agent": decision.agent,
        "reasoning": decision.reasoning,
        "retry_count": 0,
        "execution_status": "STARTED"
    }



def route_to_agent(state):

    routes = {
        "accounts": "accounts",
        "services": "services",
        "fallback": "fallback"
    }

    return routes.get(
        state.get("selected_agent"),
        "fallback"
    )
