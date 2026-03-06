from pathlib import Path
from langchain_core.messages import HumanMessage
from app.graph import build_graph


if __name__ == "__main__":
    import sys

    print("Python executable:", sys.executable)
    base_path = Path(__file__).resolve().parent.parent
    recipe_path = base_path / "examples" / "sample_recipe.txt"

    with open(recipe_path, "r") as f:
        recipe = f.read()

    app = build_graph()

    result = app.invoke({
        "messages": [HumanMessage(content=recipe)]
    })

    print("\n--- FINAL OUTPUT ---\n")
    for msg in result["messages"]:
        print(msg.content)
        print("\n-----------------\n")