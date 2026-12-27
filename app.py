
from flask import Flask, render_template, request
import pandas as pd
import pickle
from pathlib import Path

app = Flask(__name__)

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Model file path
MODEL_PATH = BASE_DIR / "LR_ALGORITHM.pkl"

# Check whether model exists
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}"
    )

# Load trained model
with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# Expected input features
EXPECTED_FEATURES = [
    "Gender",
    "age",
    "education",
    "currentSmoker",
    "cigsPerDay",
    "BPMeds",
    "prevalentStroke",
    "prevalentHyp",
    "diabetes",
    "totChol",
    "sysBP",
    "diaBP",
    "BMI",
    "heartRate",
    "glucose"
]

# Get model feature order
if hasattr(model, "feature_names_in_"):
    FEATURES = list(model.feature_names_in_)
else:
    FEATURES = EXPECTED_FEATURES.copy()

# Validate model features
if len(FEATURES) != len(EXPECTED_FEATURES) or set(FEATURES) != set(EXPECTED_FEATURES):
    raise ValueError(
        f"Model feature mismatch: {FEATURES}"
    )

print("Model loaded successfully.")
print("Features:", FEATURES)

# Check template
TEMPLATE_PATH = BASE_DIR / "templates" / "index.html"

if not TEMPLATE_PATH.exists():
    raise FileNotFoundError(
        f"HTML template not found: {TEMPLATE_PATH}"
    )


# Display dashboard
def show_page(**kwargs):

    values = {
        "form_data": {},
        "error": None,
        "result_title": None,
        "result_style": None,
        "result_description": None,
        "probability": None,
        "predicted_class": None
    }

    values.update(kwargs)

    return render_template("index.html", **values)


# Home page
@app.route("/")
def home():
    return show_page()


# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    try:

        input_values = {}

        # Get input values
        for feature in FEATURES:

            raw_value = request.form.get(feature, "").strip()

            if raw_value == "":
                return show_page(
                    form_data=request.form,
                    error=f"Please enter {feature}."
                )

            try:
                input_values[feature] = float(raw_value)

            except ValueError:
                return show_page(
                    form_data=request.form,
                    error=f"Invalid value for {feature}."
                )

        # Create DataFrame
        input_df = pd.DataFrame(
            [[input_values[feature] for feature in FEATURES]],
            columns=FEATURES
        )

        # Predict result
        prediction = int(model.predict(input_df)[0])

        # Probability
        probability = None

        if hasattr(model, "predict_proba"):

            classes = list(model.classes_)

            if 1 in classes:

                index = classes.index(1)

                probability = float(
                    model.predict_proba(input_df)[0][index] * 100
                )

        # Result
        if prediction == 1:

            result_title = "Positive Prediction"
            result_style = "high"
            result_description = (
                "The model predicted target class 1."
            )

        else:

            result_title = "Negative Prediction"
            result_style = "low"
            result_description = (
                "The model predicted target class 0."
            )

        return show_page(
            form_data=request.form,
            result_title=result_title,
            result_style=result_style,
            result_description=result_description,
            probability=round(probability, 2)
            if probability is not None else None,
            predicted_class=prediction
        )

    except Exception as e:

        app.logger.exception("Prediction failed")

        return show_page(
            form_data=request.form,
            error=f"Prediction Error: {str(e)}"
        )


if __name__ == "__main__":
    app.run(debug=True)
