# '''from pydantic import BaseModel
# from typing import List
#
#
# class Step(BaseModel):
#     step_number: int
#     title: str
#     instruction: str
#     duration_seconds: int
#
#
# class SousChefRecipe(BaseModel):
#     title: str
#     difficulty: str
#     steps: List[Step]'''
#
# from langgraph.graph import StateGraph, END
# from typing import TypedDict, Annotated, Sequence
# import operator
# from langchain_core.messages import BaseMessage
#
# # 1. Define State
# class AgentState(TypedDict):
#     messages: Annotated[Sequence[BaseMessage], operator.add]
#
# # 2. Define Node Function
# def agent(state):
#     messages = state['messages']
#     # Add your LLM call logic here
#     return {"messages": [response]}
#
# # 3. Build Graph
# workflow = StateGraph(AgentState)
# workflow.add_node("agent", agent)
# workflow.set_entry_point("agent")
# workflow.add_edge("agent", END)
#
# # 4. Compile
# app = workflow.compile()


from pydantic import BaseModel
from typing import List


class Ingredient(BaseModel):
    ingredient: str
    amount: float
    unit: str


class Step(BaseModel):
    display_name: str
    action: str
    instruction: str
    duration: int


class RecipeOutput(BaseModel):
    ingredients: List[Ingredient]
    tools: List[str]
    steps: List[Step]