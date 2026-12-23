from flask import Flask, render_template, request
from pathlib import Path
import joblib
import pandas as pd

from feature_extraction import extract_features

BASE_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates")
)

# Load trained model
model = joblib.load(BASE_DIR / "model" / "phishing_model.pkl")

feature_names = joblib.load(
    BASE_DIR / "model" / "feature_names.pkl"
)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    url = ""

    if request.method == "POST":

        url = request.form.get("url", "").strip()

        if url:

            # Extract all 18 URL features
            features = extract_features(url)

            # Convert features into DataFrame
            input_data = pd.DataFrame([features])

            # Match training feature order
            input_data = input_data.reindex(
                columns=feature_names,
                fill_value=0
            )

            # Predict website
            prediction = model.predict(input_data)[0]

            if prediction == 0:
                result = "Phishing Website"
            else:
                result = "Legitimate Website"

    return render_template(
        "index.html",
        result=result,
        url=url
    )


if __name__ == "__main__":
    app.run(debug=True)