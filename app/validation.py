def validate_recipe(recipe: dict):
    errors = []

    if "steps" not in recipe or len(recipe["steps"]) == 0:
        errors.append("No steps found.")

    if len(recipe.get("steps", [])) > 50:
        errors.append("Too many steps.")

    for step in recipe.get("steps", []):
        if not step.get("instruction"):
            errors.append(f"Step {step.get('step_number')} has empty instruction.")
        if step.get("duration_seconds", 0) <= 0:
            errors.append(f"Step {step.get('step_number')} has invalid duration.")

    return errors