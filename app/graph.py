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