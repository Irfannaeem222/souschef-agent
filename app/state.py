# from typing import TypedDict, List
# from langchain_core.messages import BaseMessage
#
# class RecipeState(TypedDict):
#     messages: List[BaseMessage]
#     ingredients: str
#     tools: str
#     steps: str
#     critique: str

from typing import TypedDict
from langchain_core.messages import BaseMessage
from recipe_schema import RecipeOutput


from typing import TypedDict, List
from langchain_core.messages import BaseMessage


class RecipeState(TypedDict, total=False):

    # original input
    messages: List[BaseMessage]

    # parsed recipe text
    parsed_recipe: str

    # extracted data
    ingredients: str
    tools: str
    steps: str

    # validation results
    validation: str
    critique: str