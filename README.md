# Design Decisions and Technical Reflection
## Problem Understanding

The goal of this project was to convert **standard recipe text** into **SousChef-style structured instructions**.

Traditional recipes are written for humans and often contain:

- inconsistent formatting
- multiple actions in a single sentence
- missing time estimates
- implicit cooking steps

However, the SousChef application requires recipes to be represented as **structured micro-steps** that are easy for beginners to follow and compatible with a timer-based cooking interface.

Because of this, the system needed to:

1. Extract structured information from unstructured text.
2. Transform instructions into **simple sequential steps**.
3. Ensure outputs follow a **consistent schema**.
4. Handle different recipe formats reliably.

To solve this problem, I implemented an **AI agent workflow using LangGraph**.

## Use of LangGraph

LangGraph was chosen because it enables building **multi-step AI workflows with control flow**.

A single LLM prompt is often insufficient for tasks like this because:

- recipes vary significantly in structure
- LLM outputs can be inconsistent
- validation and repair are needed for reliability

LangGraph allows the process to be split into **modular nodes**, where each node performs a specific task.

Advantages of using LangGraph include:

- clear separation of responsibilities
- easier debugging
- support for validation loops
- more reliable outputs compared to a single prompt

This architecture also reflects **agent-style reasoning**, where multiple steps refine the output.

## Workflow Architecture

The system is structured as a **pipeline of nodes**, each responsible for a specific transformation step.

parse_recipe

↓

extract_ingredients

↓

extract_tools

↓

generate_steps

↓

validation

↓

critique

↓

repair

↓

export JSON


Each stage progressively improves the structure and reliability of the recipe representation.
## Node Design Decisions

### 1. Parse Recipe Node

The first step cleans the raw recipe text.

Many recipes contain additional formatting such as:

- titles
- ingredient lists
- instructions sections
- unnecessary descriptions

The purpose of this node is to normalize the recipe text before further processing.

This improves the accuracy of later extraction steps.

### 2. Ingredient Extraction Node

The ingredient extraction node identifies:

- ingredient name
- quantity
- unit

The output format was designed as:

{
"ingredient": "spaghetti",
"amount": 200,
"unit": "g"
}


This structure allows:

- easy integration into databases
- consistent formatting across recipes
- easier unit conversion in the future

### 3. Tool Extraction Node

Cooking tools are important because the SousChef application asks users which tools they have available.

Examples include:

- pot
- pan
- knife
- cutting board

Extracting tools allows the system to match recipes with the user's available equipment.

This step also demonstrates how LLMs can extract **implicit information** from instructions.

### 4. Step Generation Node

This node converts instructions into **SousChef micro-steps**.

Rules for the generated steps:

- one action per step
- beginner-friendly language
- explicit instructions
- estimated duration in seconds

Example transformation:

Original instruction:

Boil pasta and fry pancetta.

Generated steps:

1. Boil water.
2. Add pasta.
3. Cook pasta.
4. Heat pan.
5. Fry pancetta.

Breaking instructions into micro-steps makes them suitable for **timer-based cooking guidance**.

## Validation Layer

LLM outputs can be inconsistent, so a validation node was added.

This node checks:

- if each step has a duration
- if the number of steps is reasonable
- if the structure follows the required format

Validation ensures that the generated instructions meet the expected schema.

## Critique and Repair Loop

Even with good prompts, LLM outputs may still contain issues such as:

- unclear instructions
- incorrect step order
- missing details

To handle this, a **critique and repair loop** was implemented.

The critique node evaluates the generated steps based on:

- beginner clarity
- logical order
- step simplicity

If issues are detected, the repair node attempts to fix them.

This introduces a **self-correction mechanism**, which improves reliability.

## JSON Output Design

The final output is exported as structured JSON.

Example:
{
"recipe": "spaghetti_carbonara",
"ingredients": [...],
"tools": [...],
"steps": [...]
}


JSON was chosen because it is:

- widely used in APIs
- easily processed by applications
- compatible with databases and spreadsheets

## Evaluation

The system was tested on **10 different recipes** with varying formats.

Recipes included:

- pasta
- soup
- salad
- stir fry
- baked dishes

Evaluation criteria:

- ingredient extraction accuracy
- tool detection accuracy
- clarity of generated steps
- JSON validity

## What Went Well

Several aspects of the project worked well.

### Modular Workflow

The LangGraph node structure made the system easier to debug and extend.

### Reliable Output Structure

The validation and critique nodes improved consistency.

### Flexibility

The system handled multiple recipe styles without requiring manual formatting.

## Challenges

### LLM Output Variability

The model sometimes produced:

- explanatory text
- markdown formatting
- incomplete JSON

A JSON cleaning function was implemented to address this.

### API Rate Limits

Rate limits occurred when processing multiple recipes.

This was handled by implementing retry logic.

### File Path Handling

Handling multiple folders (`app`, `examples`, `outputs`) required careful path management.

## Future Improvements

Possible improvements include:

- detecting parallel cooking steps
- improving duration estimation
- integrating the system with application

## Reflection

This project demonstrates how **LLM agent workflows can transform unstructured text into structured data pipelines**.

Using LangGraph made it possible to:

- break the problem into smaller tasks
- validate outputs
- implement self correction loops

These techniques are essential when building reliable AI systems that process real world text.

## Project Setup

Follow these steps to set up the project locally.

### 1. Clone the Repository

Clone the project from GitHub.

Git clone https://github.com/Irfannaeem222/souschef-agent.git

cd souschef-agent

# 2. Create a Virtual Environment
python -m venv .venv

# 3. Activate the Virtual Environment
Windows

- .venv\Scripts\activate

Mac / Linux

- source .venv/bin/activate

# 4. Install Dependencies
- pip install -r requirements.txt
# 5. Configure Environment Variables
Configure Environment Variables

Example:

GROQ_API_KEY=api_key_here

This API key is required to run the LangGraph workflow using the Groq API.

# Running the Project
python app/main.py

# Example Terminal Output
Saved: outputs/sample_recipe.json
Saved: outputs/sample_recipe1.json
Saved: outputs/sample_recipe2.json

## Project Structure

```
souschef-agent/
│
├── app/
│   ├── main.py
│   ├── graph.py
│   ├── nodes.py
│   └── state.py
│
├── examples/
│   ├── recipe1.txt
│   ├── recipe2.txt
│   └── ...
│
├── outputs/
│   ├── recipe1.json
│   └── recipe2.json
│
├── requirements.txt
├── .env.example
└── README.md
```








