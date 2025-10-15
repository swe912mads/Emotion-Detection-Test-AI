from flask import Flask, render_template, request
import sys
import os
# Ensure the project root is on sys.path (it usually is when running from repo root)
# and import from the `Scripts` package which exists in the repo. Avoid adding a
# non-existent 'scripts' path which can cause import issues.
from Scripts.preprocess import clean_text
from Scripts.predict import predict_emotion

# The project has templates under templates/templates/index.html —
# point Flask at that nested folder so render_template can find index.html
app = Flask(__name__, template_folder="templates/templates")

@app.route("/", methods=["GET", "POST"])
def home():
    emotion = ""
    confidence = ""
    user_text = ""
    is_fallback = False

    if request.method == "POST":
        user_text = request.form["user_text"]
        cleaned_text = clean_text(user_text)
        emotion, confidence, is_fallback = predict_emotion(cleaned_text)

    return render_template(
        "index.html",
        emotion=emotion,
        confidence=confidence,
        user_text=user_text,
        is_fallback=is_fallback,
    )

if __name__ == "__main__":
    app.run(debug=True)
