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