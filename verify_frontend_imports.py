import sys
import os

# Add project root to sys.path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

print(f"Testing imports from project root: {project_root}")

files_to_test = [
    "frontend.app",
    "frontend.components.sidebar",
    "frontend.components.chat_area",
    "frontend.components.upload_panel",
    "frontend.pages.dashboard",
    "frontend.pages.documents",
    "frontend.pages.memory",
    "frontend.pages.analytics"
]

success_count = 0
for module_path in files_to_test:
    try:
        __import__(module_path)
        print(f"SUCCESS: {module_path} imported.")
        success_count += 1
    except Exception as e:
        print(f"FAILURE: {module_path} could not be imported. Error: {e}")

if success_count == len(files_to_test):
    print("\nALL FRONTEND IMPORTS VERIFIED SUCCESSFULLY.")
else:
    print(f"\nVERIFICATION FAILED: {len(files_to_test) - success_count} modules failed to import.")
    sys.exit(1)
