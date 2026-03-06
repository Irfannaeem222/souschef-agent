import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

llm = ChatGroq(
    model="llama-3.1-8b-instant",  # smaller model
    groq_api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)


# 1️⃣ Structure Node
def structure_node(state):
    recipe_text = state["messages"][-1].content

    prompt = f"""
You are SousChef AI.

Convert this recipe into:
- Beginner friendly steps
- One action per step
- Clear and simple language
- Include estimated duration in seconds

Recipe:
{recipe_text}
"""

    response = llm.invoke(prompt)

    return {
        "messages": [
            AIMessage(content=response.content)
        ]
    }


# 2️⃣ Critique Node
def critique_node(state):
    structured_recipe = state["messages"][-1].content

    critique_prompt = f"""
Review this recipe.

Check:
- Beginner clarity
- One action per step
- Logical order

If good, say OK.
Otherwise explain what should be improved.

Recipe:
{structured_recipe}
"""

    critique = llm.invoke(critique_prompt)

    return {
        "messages": [
            AIMessage(content=critique.content)
        ]
    }