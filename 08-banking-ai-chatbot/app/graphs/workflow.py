# STEP 3 - Bind nodes together using Edges
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from app.graphs.state import BankingState
from app.security.guardrails import BankingGuardrails

def build_banking_graph(checkpointer):
    banking_graph_builder = StateGraph(BankingState)

    def validate_input(state: BankingState):
        message = state['messages'][-1]['content'].content
        result = BankingGuardrails.validate_input(message)
        if not result.allowed:
            return {
                "response": "Your request cannot be processed due to security restrictions.",
                "execution_status": "BLOCKED"
            }
        return {
            "execution_status": "VALIDATED"
        }
    
    # Node registration
    banking_graph_builder.add_node("validate", validate_input)
    banking_graph_builder.add_node("coordinator", coordinator)

# Add edges to nodes
tools_graph_builder.add_edge(START, "assistant")
tools_graph_builder.add_conditional_edges(
    "assistant",
    route_after_assistant,
    {
        "tools": "tools",
        END: END
    }
)
tools_graph_builder.add_edge("tools", "assistant")

tool_graph = tools_graph_builder.compile()
print('Tool graph is ready')
