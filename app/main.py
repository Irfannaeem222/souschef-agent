# # from pathlib import Path
# # from langchain_core.messages import HumanMessage
# # from app.graph import build_graph
# #
# #
# # if __name__ == "__main__":
# #     import sys
# #
# #     print("Python executable:", sys.executable)
# #     base_path = Path(__file__).resolve().parent.parent
# #     recipe_path = base_path / "examples" / "sample_recipe.txt"
# #
# #     with open(recipe_path, "r") as f:
# #         recipe = f.read()
# #
# #     app = build_graph()
# #
# #     result = app.invoke({
# #         "messages": [HumanMessage(content=recipe)]
# #     })
# #
# #     print("\n--- FINAL OUTPUT ---\n")
# #     for msg in result["messages"]:
# #         print(msg.content)
# #         print("\n-----------------\n")
#
#
#
#
# from graph import build_graph
# from langchain_core.messages import HumanMessage
# import os
# import json
# from pathlib import Path
#
# def run():
#
#     graph = build_graph()
#
#     recipes = [
#         "examples/sample_recipe.txt",
#         "examples/sample_recipe1.txt",
#     ]
#     output_folder = Path("outputs")
#     output_folder.mkdir(exist_ok=True)
#
#     for r in recipes:
#         recipe_text = open(r).read()
#         result = graph.invoke({"messages": [HumanMessage(content=recipe_text)]})
#
#         print("\nIngredients:\n", result["ingredients"])
#         print("\nTools:\n", result["tools"])
#         print("\nSteps:\n", result["steps"])
#         output_data = {
#             "ingredients": result.get("ingredients"),
#             "tools": result.get("tools"),
#             "steps": result.get("steps"),
#             "critique": result.get("critique")
#         }
#
#         recipe_name = Path(r).stem
#         output_file = output_folder / f"{recipe_name}.json"
#
#         with open(output_file, "w", encoding="utf-8") as f:
#             json.dump(output_data, f, indent=4)
#
#         print(f"Saved: {output_file}")
#
#
# if __name__ == "__main__":
#     print("API KEY:", os.getenv("GROQ_API_KEY"))
#     run()
#

from graph import build_graph
from langchain_core.messages import HumanMessage
from pathlib import Path
import json
import re


def clean_json(text):
    """
    Convert LLM JSON text into Python object
    """

    if isinstance(text, list) or isinstance(text, dict):
        return text

    if text is None:
        return None

    # remove markdown
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    # extract first json array or object
    match = re.search(r"(\[.*\]|\{.*\})", text, re.DOTALL)

    if match:
        text = match.group(0)

    try:
        return json.loads(text)
    except:
        return text

def run():

    graph = build_graph()

    recipes = list(Path("../examples").glob("*.txt"))

    for recipe in recipes:

        text = open(recipe).read()

        result = graph.invoke({
            "messages": [HumanMessage(content=text)]
        })

        output = {
            "recipe": recipe.stem,
            "ingredients": clean_json(result.get("ingredients")),
            "tools": clean_json(result.get("tools")),
            "steps": clean_json(result.get("steps"))
        }

        output_path = Path("../outputs") / f"{recipe.stem}.json"

        with open(output_path, "w") as f:
            json.dump(output, f, indent=4)

        print("Saved:", output_path)


if __name__ == "__main__":
    run()