def generate_plan(repo_summary):
    print("⚠️ Skipping LLM call (quota exceeded). Using static plan instead.")
    return """
    Implementation Plan:
    1. Add 'tags' and 'category' fields to the Note model.
    2. Create a new controller method 'searchNotes' to filter by tags, category, or text.
    3. Add a new route '/notes/search' to expose this functionality.
    4. Preserve existing CRUD operations.
    """
