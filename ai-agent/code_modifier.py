import re
import os

def modify_code(repo_path):

    model_path = os.path.join(repo_path, "app", "models", "note.model.js")
    controller_path = os.path.join(repo_path, "app", "controllers", "note.controller.js")
    routes_path = os.path.join(repo_path, "app", "routes", "note.routes.js")


    # 1️⃣ Update model    
    with open(model_path, "r") as f:
        content = f.read()
    if "tags" not in content:
        content = re.sub(r"content:\s*String", "content: String,\n  tags: [String],\n  category: String", content)
        with open(model_path, "w") as f:
            f.write(content)
        print("✅ Added tags and category fields to model.")

    # 2️⃣ Add search endpoint
    search_code = """
exports.searchNotes = async (req, res) => {
  const { query, tag, category } = req.query;
  const filter = {};
  if (query) filter.$text = { $search: query };
  if (tag) filter.tags = tag;
  if (category) filter.category = category;
  const notes = await Note.find(filter);
  res.send(notes);
};
"""
    with open(controller_path, "a") as f:
        f.write(search_code)
    print("✅ Added searchNotes controller.")

    # 3️⃣ Add route
    with open(routes_path, "a") as f:
        f.write("\n  app.get('/notes/search', notes.searchNotes);\n")
    print("✅ Added /notes/search route.")

