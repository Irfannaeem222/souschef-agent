# # import os
# # from pathlib import Path
# # from dotenv import load_dotenv
# # from langchain_groq import ChatGroq
# # from langchain_core.messages import HumanMessage, AIMessage
# # from langchain_core.prompts import ChatPromptTemplate
# #
# # # Load environment variables
# # env_path = Path(__file__).resolve().parent.parent / ".env"
# # load_dotenv(dotenv_path=env_path)
# #
# # llm = ChatGroq(
# #     model="llama-3.1-8b-instant",  # smaller model
# #     groq_api_key=os.getenv("GROQ_API_KEY"),
# #     temperature=0
# # )
# #
# #
# # # 1️⃣ Structure Node
# # def structure_node(state):
# #     recipe_text = state["messages"][-1].content
# #
# #     prompt = f"""
# # You are SousChef AI.
# #
# # Convert this recipe into:
# # - Beginner friendly steps
# # - One action per step
# # - Clear and simple language
# # - Include estimated duration in seconds
# #
# # Recipe:
# # {recipe_text}
# # """
# #
# #     response = llm.invoke(prompt)
# #
# #     return {
# #         "messages": [
# #             AIMessage(content=response.content)
# #         ]
# #     }
# #
# #
# # # 2️⃣ Critique Node
# # def critique_node(state):
# #     structured_recipe = state["messages"][-1].content
# #
# #     critique_prompt = f"""
# # Review this recipe.
# #
# # Check:
# # - Beginner clarity
# # - One action per step
# # - Logical order
# #
# # If good, say OK.
# # Otherwise explain what should be improved.
# #
# # Recipe:
# # {structured_recipe}
# # """
# #
# #     critique = llm.invoke(critique_prompt)
# #
# #     return {
# #         "messages": [
# #             AIMessage(content=critique.content)
# #         ]
# #     }
#
# import os
# from pathlib import Path
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# env_path = Path(__file__).resolve().parent.parent / ".env"
# load_dotenv(env_path)
#
# print("DEBUG API KEY:", os.getenv("GROQ_API_KEY"))
#
# llm = ChatGroq(
#     model="llama-3.1-8b-instant",
#     groq_api_key=os.getenv("GROQ_API_KEY"),
#     temperature=0
# )
#
# def ingredient_node(state):
#     recipe_text = state["messages"][-1].content
#
#     prompt = f"""
# Extract ingredients from this recipe.
#
# Return JSON list:
# [
#   {{"ingredient":"", "amount":"", "unit":""}}
# ]
#
# Recipe:
# {recipe_text}
# """
#
#     response = llm.invoke(prompt)
#
#     return {
#         "ingredients": response.content
#     }
#
# def tool_node(state):
#
#     recipe_text = state["messages"][-1].content
#
#     prompt = f"""
# List cooking tools required for this recipe.
#
# Return JSON list.
#
# Recipe:
# {recipe_text}
# """
#
#     response = llm.invoke(prompt)
#
#     return {
#         "tools": response.content
#     }
#
# def steps_node(state):
#
#     recipe_text = state["messages"][-1].content
#
#     prompt = f"""
# Convert this recipe into SousChef style micro steps.
#
# Rules:
# - One action per step
# - Beginner friendly
# - Include duration in seconds
#
# Return JSON list:
# [
#  {{
#    "display_name":"",
#    "action":"",
#    "instruction":"",
#    "duration":0
#  }}
# ]
#
# Recipe:
# {recipe_text}
# """
#
#     response = llm.invoke(prompt)
#
#     return {
#         "steps": response.content
#     }
#
# def critique_node(state):
#
#     steps = state["steps"]
#
#     critique_prompt = f"""
# Review these SousChef steps.
#
# Check:
# - One action per step
# - Beginner clarity
# - Logical order
# - Duration present
#
# If correct return: OK
#
# Otherwise return:
# FIX + explanation.
#
# Steps:
# {steps}
# """
#
#     critique = llm.invoke(critique_prompt)
#
#     return {
#         "critique": critique.content
#     }
#
# def repair_node(state):
#
#     steps = state["steps"]
#     critique = state["critique"]
#
#     prompt = f"""
# Fix these recipe steps.
#
# Problems:
# {critique}
#
# Steps:
# {steps}
#
# Return corrected JSON.
# """
#
#     response = llm.invoke(prompt)
#
#     return {
#         "steps": response.content
#     }
#


import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq


# -----------------------------------------
# Load environment variables
# -----------------------------------------
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)


# -----------------------------------------
# Initialize LLM
# -----------------------------------------
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)


# -----------------------------------------
# 1️⃣ Parse Recipe Node
# -----------------------------------------
def parse_recipe_node(state):

    recipe_text = state["messages"][-1].content

    prompt = f"""
Clean and structure this recipe text.

Extract:
- title
- ingredients section
- instructions section

Return the cleaned recipe text.

Recipe:
{recipe_text}
"""

    result = llm.invoke(prompt)

    return {
        **state,
        "parsed_recipe": result.content
    }


# -----------------------------------------
# 2️⃣ Extract Ingredients Node
# -----------------------------------------
def extract_ingredients_node(state):

    recipe = state["parsed_recipe"]

    prompt = f"""
Extract ingredients from this recipe.

Return ONLY JSON:

[
  {{
    "ingredient": "",
    "amount": 0,
    "unit": ""
  }}
]

Recipe:
{recipe}
"""

    result = llm.invoke(prompt)

    return {
        **state,
        "ingredients": result.content
    }


# -----------------------------------------
# 3️⃣ Extract Tools Node
# -----------------------------------------
def extract_tools_node(state):

    recipe = state["parsed_recipe"]

    prompt = f"""
List cooking tools required for this recipe.

Return ONLY JSON list.

Example:

[
 "pan",
 "knife",
 "cutting board"
]

Recipe:
{recipe}
"""

    result = llm.invoke(prompt)

    return {
        **state,
        "tools": result.content
    }


# -----------------------------------------
# 4️⃣ Generate Steps Node
# -----------------------------------------
def generate_steps_node(state):

    recipe = state["parsed_recipe"]

    prompt = f"""
Convert this recipe into SousChef micro steps.

Rules:
- One action per step
- Beginner friendly
- Include duration in seconds

Return ONLY JSON:

[
 {{
  "display_name": "",
  "action": "",
  "instruction": "",
  "duration": 0
 }}
]

Recipe:
{recipe}
"""

    result = llm.invoke(prompt)

    return {
        **state,
        "steps": result.content
    }


# -----------------------------------------
# 5️⃣ Validation Node
# -----------------------------------------
def validation_node(state):

    steps = state["steps"]

    prompt = f"""
Validate these cooking steps.

Check:
- each step has duration
- one action per step
- maximum 50 steps

If valid return: OK

If invalid explain the issue.

Steps:
{steps}
"""

    result = llm.invoke(prompt)

    return {
        **state,
        "validation": result.content
    }


# -----------------------------------------
# 6️⃣ Critique Node
# -----------------------------------------
def critique_node(state):

    steps = state["steps"]

    prompt = f"""
Critique these cooking steps.

Check:
- beginner clarity
- logical cooking order
- clear instructions

If everything is good return: OK

Otherwise explain the problems.

Steps:
{steps}
"""

    result = llm.invoke(prompt)

    return {
        **state,
        "critique": result.content
    }


# -----------------------------------------
# 7️⃣ Repair Node
# -----------------------------------------
def repair_node(state):

    steps = state["steps"]
    critique = state["critique"]

    prompt = f"""
Fix the cooking steps based on the critique.

Critique:
{critique}

Steps:
{steps}

Return corrected JSON steps.
"""

    result = llm.invoke(prompt)

    return {
        **state,
        "steps": result.content
    }