# Emotion Detection AI

Small Flask app that demonstrates text emotion detection with a safe development setup.
The project lazily loads a Hugging Face model for real predictions when available, and falls
back to a lightweight keyword heuristic so the web UI works without heavy dependencies.

## Quick overview
- `main.py` - Flask application (routes + rendering)
- `run.py` - wrapper to run the Flask app from repo root (handles non-standard folder names)
- `scripts/` - helper package
  - `preprocess.py` - `clean_text()` utility
  - `predict.py` - `predict_emotion()` (lazy model load + fallback)
- `templates/templates/index.html` - web UI template

## Run locally (Windows PowerShell)
1. Activate virtualenv (if present):
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

2. Install required packages:
```powershell
& .\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Quick install script
There's a small PowerShell installer at `install.ps1` that creates a `.\venv`, upgrades pip, and installs `requirements.txt`.

Run it from PowerShell (recommended):
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass; .\install.ps1
```

To also install optional model dependencies (transformers + CPU PyTorch):
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass; .\install.ps1 -InstallModelDependencies
```


3. (Optional) To enable model-based predictions install transformers and torch:
```powershell
& .\venv\Scripts\python.exe -m pip install transformers
& .\venv\Scripts\python.exe -m pip install --index-url https://download.pytorch.org/whl/cpu torch
```

4. Run the app from repo root:
```powershell
& .\venv\Scripts\python.exe run.py
# then open http://127.0.0.1:5000 in your browser
```

## What to say in a short demo / presentation
- Goal: show a working proof-of-concept for emotion detection using both model and heuristic.
- Design choices:
  - Lazy model loading keeps development fast and avoids forcing users to download large models.
  - Keyword-based fallback ensures the UI stays usable without external packages or network.
  - `run.py` simplifies running from the repo root even when files are nested.
- Demo steps:
  1. Show the UI, type "I am very happy today!" → expect `happy`.
 2. Type "I feel so sad" → expect `sad`.
 3. If the model isn't installed, point out the fallback notice and explain confidence coloring.

## Troubleshooting
- `TemplateNotFound: index.html` → verify `templates/templates/index.html` exists or update `main.py` template path.
- `ModuleNotFoundError: transformers` → install transformers and torch in the same Python used to run the app.
- Port in use → change `app.run(port=...)` in `run.py`/`main.py`.

## Next steps / Improvements
- Add unit tests for preprocessing and prediction.
- Add CI to install or cache the model (for reproducible demos).
- Replace the heuristic fallback with a small fine-tuned model if higher accuracy is needed.

---
This README is intentionally short so it fits in one page for quick GitHub browsing and presentations.
