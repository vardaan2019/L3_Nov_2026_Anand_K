
# state.py

from typing import Annotated, TypedDict, Optional
from langchain_core.messages import AnyMessage, BaseMessage
from langgraph.graph.message import add_messages

class BankingState(TypedDict, total=False):

    # Conversation
    messages: list[BaseMessage]

    # Identity
    customer_id: str
    session_id: str

    # Workflow information
    selected_agent: str

    # Execution
    tool_result: Optional[dict]

    execution_status: str
    response: Optional[str]