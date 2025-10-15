from pathlib import Path
import sys
import importlib.util

# Ensure repo root is on sys.path so imports like `from scripts.preprocess import ...` work
repo_root = Path(__file__).resolve().parent
if str(repo_root) not in sys.path:
    sys.path.insert(0, str(repo_root))

# Look for main.py in the repo root first, then fall back to the subfolder
root_main = repo_root / "main.py"
subfolder_main = repo_root / "emotion detection ai" / "main.py"

if root_main.exists():
    app_path = root_main
elif subfolder_main.exists():
    app_path = subfolder_main
else:
    raise SystemExit(
        f"Could not find 'main.py' in repo root ({root_main}) or in the subfolder ({subfolder_main})."
    )

spec = importlib.util.spec_from_file_location("app_module", str(app_path))
app_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app_module)

if not hasattr(app_module, "app"):
    raise SystemExit("Imported module does not expose 'app' (Flask instance). Check 'main.py'.")

app = app_module.app

if __name__ == "__main__":
    app.run(debug=True)



