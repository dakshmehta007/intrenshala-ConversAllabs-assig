import os

def explore_repo(repo_path):
    print(f"Exploring repository at {repo_path}...")
    js_files = []
    for root, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith(".js"):
                js_files.append(os.path.join(root, file))
    print(f"Found {len(js_files)} JavaScript files.")
    return js_files
