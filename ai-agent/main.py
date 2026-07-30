from repo_explorer import explore_repo
from agent_core import generate_plan
from code_modifier import modify_code

REPO_PATH = ".."

def main():
    files = explore_repo(REPO_PATH)
    summary = f"Repository contains {len(files)} JS files including models, controllers, and routes."
    plan = generate_plan(summary)
    print("\n🧠 Implementation Plan:\n", plan)
    modify_code(REPO_PATH)
    print("\n🎯 Task complete! Code modified successfully.")

if __name__ == "__main__":
    main()
