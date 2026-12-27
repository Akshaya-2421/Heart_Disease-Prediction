from flask import Flask, render_template, request
import pandas as pd
import pickle
from pathlib import Path

app = Flask(__name__)

# Load trained Logistic Regression model
MODEL_PATH = Path(__file__).with_name("LR_ALGORITHM.pkl")

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

# Expected model input features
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

# Use the exact feature order from model training
if hasattr(model, "feature_names_in_"):
    FEATURES = list(model.feature_names_in_)
else:
    FEATURES = EXPECTED_FEATURES

if set(FEATURES) != set(EXPECTED_FEATURES):
    raise ValueError(
        "The model features do not match the 15 HTML input fields. "
        f"Model features: {FEATURES}"
    )

print("Model loaded successfully.")
print("Expected feature order:", FEATURES)


def show_page(**kwargs):
    """Render the dashboard with safe default values."""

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


@app.route("/")
def home():
    return show_page()


@app.route("/predict", methods=["POST"])
def predict():

    try:
        input_values = {}

        # Read every feature using the exact model feature names
        for feature in FEATURES:

            raw_value = request.form.get(feature, "").strip()

            if raw_value == "":
                return show_page(
                    form_data=request.form,
                    error=f"Please enter a value for {feature}."
                )

            try:
                input_values[feature] = float(raw_value)
            except ValueError:
                return show_page(
                    form_data=request.form,
                    error=f"Invalid numeric value for {feature}."
                )

        # Create DataFrame in the exact model training order
        input_df = pd.DataFrame(
            [[input_values[feature] for feature in FEATURES]],
            columns=FEATURES
        )

        # Predict target class
        prediction = int(model.predict(input_df)[0])

        # Get probability for class 1, if supported
        probability = None

        if hasattr(model, "predict_proba"):
            classes = list(model.classes_)

            if 1 in classes:
                class_index = classes.index(1)
                probability = float(
                    model.predict_proba(input_df)[0][class_index] * 100
                )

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
        return show_page(
            form_data=request.form,
            error=f"Prediction Error: {str(e)}"
        )


if __name__ == "__main__":
    app.run(debug=True)