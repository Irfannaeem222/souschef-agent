# from graph import build_graph
# from langchain_core.messages import HumanMessage
# from pathlib import Path
# import json
# import re
#
#
# def clean_json(text):
#     """
#     Convert LLM JSON text into Python object
#     """
#
#     if isinstance(text, list) or isinstance(text, dict):
#         return text
#
#     if text is None:
#         return None
#
#     # remove markdown
#     text = re.sub(r"```json", "", text)
#     text = re.sub(r"```", "", text)
#
#     # extract first json array or object
#     match = re.search(r"(\[.*\]|\{.*\})", text, re.DOTALL)
#
#     if match:
#         text = match.group(0)
#
#     try:
#         return json.loads(text)
#     except:
#         return text
#
# def run():
#
#     graph = build_graph()
#
#     recipes = list(Path("../examples").glob("*.txt"))
#
#     for recipe in recipes:
#
#         text = open(recipe).read()
#
#         result = graph.invoke({
#             "messages": [HumanMessage(content=text)]
#         })
#
#         output = {
#             "recipe": recipe.stem,
#             "ingredients": clean_json(result.get("ingredients")),
#             "tools": clean_json(result.get("tools")),
#             "steps": clean_json(result.get("steps"))
#         }
#
#         output_path = Path("../outputs") / f"{recipe.stem}.json"
#
#         with open(output_path, "w") as f:
#             json.dump(output, f, indent=4)
#
#         print("Saved:", output_path)
#
#
# if __name__ == "__main__":
#     run()

from graph import build_graph
from langchain_core.messages import HumanMessage
from pathlib import Path
import json
import re


# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent
EXAMPLES_DIR = BASE_DIR / "examples"
OUTPUTS_DIR = BASE_DIR / "outputs"


def clean_json(text):
    """
    Convert LLM JSON text into Python objects
    """

    if isinstance(text, (list, dict)):
        return text

    if text is None:
        return None

    # remove markdown
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    # extract JSON object or array
    match = re.search(r"(\[.*\]|\{.*\})", text, re.DOTALL)

    if match:
        text = match.group(0)

    try:
        return json.loads(text)
    except Exception:
        return text


def run():

    graph = build_graph()

    # ensure outputs folder exists
    OUTPUTS_DIR.mkdir(exist_ok=True)

    recipes = list(EXAMPLES_DIR.glob("*.txt"))

    for recipe in recipes:

        text = recipe.read_text()

        result = graph.invoke({
            "messages": [HumanMessage(content=text)]
        })

        output = {
            "recipe": recipe.stem,
            "ingredients": clean_json(result.get("ingredients")),
            "tools": clean_json(result.get("tools")),
            "steps": clean_json(result.get("steps"))
        }

        output_path = OUTPUTS_DIR / f"{recipe.stem}.json"

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(output, f, indent=4)

        print("Saved:", output_path)


if __name__ == "__main__":
    run()