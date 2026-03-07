# # '''from langgraph.graph import StateGraph, END
# # from typing import TypedDict
# # from .nodes import structure_recipe, schema_validator, quality_critic, repair_node
# #
# #
# # class AgentState(TypedDict):
# #     recipe_input: str
# #     structured_output: dict
# #     validation_errors: list
# #     critique: str
# #
# #
# # def build_graph():
# #     builder = StateGraph(AgentState)
# #
# #     builder.add_node("structure", structure_recipe)
# #     builder.add_node("validate", schema_validator)
# #     builder.add_node("critic", quality_critic)
# #     builder.add_node("repair", repair_node)
# #
# #     builder.set_entry_point("structure")
# #
# #     builder.add_edge("structure", "validate")
# #     builder.add_edge("validate", "critic")
# #
# #     def should_repair(state):
# #         if state.get("validation_errors") or state.get("critique") != "OK":
# #             return "repair"
# #         return END
# #
# #     builder.add_conditional_edges(
# #         "critic",
# #         should_repair,
# #         {"repair": "repair", END: END},
# #     )
# #
# #     builder.add_edge("repair", "validate")
# #
# #     return builder.compile() '''
# #
# # from langgraph.graph import StateGraph, END
# # from typing import TypedDict, Annotated, Sequence
# # import operator
# # from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
# # from .nodes import structure_node, critique_node
# #
# #
# # # 1️⃣ Define State
# # class AgentState(TypedDict):
# #     messages: Annotated[Sequence[BaseMessage], operator.add]
# #
# #
# # # 2️⃣ Build Graph
# # def build_graph():
# #     workflow = StateGraph(AgentState)
# #
# #     workflow.add_node("structure", structure_node)
# #     workflow.add_node("critic", critique_node)
# #
# #     workflow.set_entry_point("structure")
# #     workflow.add_edge("structure", "critic")
# #     workflow.add_edge("critic", END)
# #
# #     return workflow.compile()
#
#
#
# from langgraph.graph import StateGraph, END
# from state import RecipeState
# from nodes import (
#     ingredient_node,
#     tool_node,
#     steps_node,
#     critique_node,
#     repair_node
# )
# def critique_router(state):
#
#     critique = state["critique"]
#
#     if "OK" in critique:
#         return "export"
#
#     return "repair"
#
# def build_graph():
#
#     graph = StateGraph(RecipeState)
#
#     graph.add_node("ingredients", ingredient_node)
#     graph.add_node("tools", tool_node)
#     graph.add_node("steps", steps_node)
#     graph.add_node("critique", critique_node)
#     graph.add_node("repair", repair_node)
#
#     graph.set_entry_point("ingredients")
#
#     graph.add_edge("ingredients", "tools")
#     graph.add_edge("tools", "steps")
#     graph.add_edge("steps", "critique")
#
#     graph.add_conditional_edges(
#         "critique",
#         critique_router,
#         {
#             "export": END,
#             "repair": "repair"
#         }
#     )
#
#     graph.add_edge("repair", "critique")
#
#     return graph.compile()
#

from langgraph.graph import StateGraph, END

from state import RecipeState

from nodes import (
    parse_recipe_node,
    extract_ingredients_node,
    extract_tools_node,
    generate_steps_node,
    validation_node,
    critique_node,
    repair_node
)


# -----------------------------------------
# Validation Router
# -----------------------------------------
def validation_router(state):

    if "OK" in state["validation"]:
        return "critique"

    return "repair"


# -----------------------------------------
# Critique Router
# -----------------------------------------
def critique_router(state):

    if "OK" in state["critique"]:
        return "end"

    return "repair"


# -----------------------------------------
# Build Graph
# -----------------------------------------
def build_graph():

    graph = StateGraph(RecipeState)

    # Add nodes
    graph.add_node("parse_recipe", parse_recipe_node)
    graph.add_node("extract_ingredients", extract_ingredients_node)
    graph.add_node("extract_tools", extract_tools_node)
    graph.add_node("generate_steps", generate_steps_node)
    graph.add_node("validation", validation_node)
    graph.add_node("critique", critique_node)
    graph.add_node("repair", repair_node)

    # Entry point
    graph.set_entry_point("parse_recipe")

    # Normal flow
    graph.add_edge("parse_recipe", "extract_ingredients")
    graph.add_edge("extract_ingredients", "extract_tools")
    graph.add_edge("extract_tools", "generate_steps")
    graph.add_edge("generate_steps", "validation")

    # Validation decision
    graph.add_conditional_edges(
        "validation",
        validation_router,
        {
            "critique": "critique",
            "repair": "repair"
        }
    )

    # Critique decision
    graph.add_conditional_edges(
        "critique",
        critique_router,
        {
            "end": END,
            "repair": "repair"
        }
    )

    # Repair loop
    graph.add_edge("repair", "validation")

    return graph.compile()