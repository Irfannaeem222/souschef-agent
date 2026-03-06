'''from langgraph.graph import StateGraph, END
from typing import TypedDict
from .nodes import structure_recipe, schema_validator, quality_critic, repair_node


class AgentState(TypedDict):
    recipe_input: str
    structured_output: dict
    validation_errors: list
    critique: str


def build_graph():
    builder = StateGraph(AgentState)

    builder.add_node("structure", structure_recipe)
    builder.add_node("validate", schema_validator)
    builder.add_node("critic", quality_critic)
    builder.add_node("repair", repair_node)

    builder.set_entry_point("structure")

    builder.add_edge("structure", "validate")
    builder.add_edge("validate", "critic")

    def should_repair(state):
        if state.get("validation_errors") or state.get("critique") != "OK":
            return "repair"
        return END

    builder.add_conditional_edges(
        "critic",
        should_repair,
        {"repair": "repair", END: END},
    )

    builder.add_edge("repair", "validate")

    return builder.compile() '''

from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated, Sequence
import operator
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from .nodes import structure_node, critique_node


# 1️⃣ Define State
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]


# 2️⃣ Build Graph
def build_graph():
    workflow = StateGraph(AgentState)

    workflow.add_node("structure", structure_node)
    workflow.add_node("critic", critique_node)

    workflow.set_entry_point("structure")
    workflow.add_edge("structure", "critic")
    workflow.add_edge("critic", END)

    return workflow.compile()