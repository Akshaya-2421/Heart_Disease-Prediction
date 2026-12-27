# 🫀 Cardio-Score – AI Heart Disease Prediction

## 1. About the Project

Cardio-Score is a Machine Learning-based web application developed to predict the target class using patient health information.

The project uses the **Logistic Regression** algorithm to generate predictions from 15 patient input features. A simple and user-friendly web dashboard is developed using Flask, HTML, and CSS.

Users can enter patient health details through the dashboard and submit the information. The trained machine learning model processes the input and displays the predicted result on the webpage.

This project demonstrates how Machine Learning can be integrated into a web application using Python and Flask.

## 2. Project Objectives

The main objectives of this project are:

- To develop a machine learning model using Logistic Regression.
- To use patient health information as input for prediction.
- To integrate the trained model with a Flask web application.
- To create a simple dashboard for entering patient details.
- To display the prediction result on the website.
- To understand how machine learning models can be used in real-world application development.

## 3. Technologies Used

The following technologies and tools are used in this project.

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Handling and processing input data |
| NumPy | Numerical data operations |
| Scikit-learn | Machine learning model |
| Logistic Regression | Prediction algorithm |
| Flask | Backend web framework |
| HTML | Creating the webpage structure |
| CSS | Designing and styling the dashboard |
| Pickle | Loading the saved machine learning model |
| Gunicorn | Running the application in deployment environments |

## 4. Machine Learning Algorithm

### Logistic Regression

Logistic Regression is a supervised machine learning algorithm commonly used for classification problems.

In this project, Logistic Regression is used to predict one of two target classes:

- **Class 0:** Negative Prediction
- **Class 1:** Positive Prediction

The trained model is saved as:

`LR_ALGORITHM.pkl`

The Flask application loads this saved model and uses it to predict the result based on the values entered by the user.

If the model supports probability prediction, the application also displays the probability of class 1.

**Note:** The displayed probability is a model output and should not be interpreted as a medically validated risk percentage.

## 5. Input Features

The application accepts 15 patient health-related input features.

| No. | Feature Name | Description |
|---|---|---|
| 1 | Gender | Patient gender |
| 2 | age | Patient age |
| 3 | education | Education category |
| 4 | currentSmoker | Whether the patient currently smokes |
| 5 | cigsPerDay | Cigarettes smoked per day |
| 6 | BPMeds | Whether the patient uses blood pressure medication |
| 7 | prevalentStroke | Previous stroke information |
| 8 | prevalentHyp | Hypertension information |
| 9 | diabetes | Diabetes information |
| 10 | totChol | Total cholesterol level |
| 11 | sysBP | Systolic blood pressure |
| 12 | diaBP | Diastolic blood pressure |
| 13 | BMI | Body Mass Index |
| 14 | heartRate | Heart rate |
| 15 | glucose | Glucose level |

**Target Column:** `Heart_stroke`

The application displays the model's predicted class as either 0 or 1.

## 6. Project Features

### User-Friendly Dashboard
- Simple and organized dashboard design.
- Dark-themed interface.
- Patient information displayed in separate sections.
- Easy-to-use input fields and dropdown menus.

### Patient Information
The dashboard collects information in three main groups:

1. Demographics
2. Smoking and Medication
3. General Health

### Prediction System
- Accepts 15 input features.
- Sends entered information to the Flask backend.
- Uses the trained Logistic Regression model.
- Displays positive or negative prediction results.

### Prediction Details
- Displays the predicted class.
- Displays class 1 probability when supported by the model.
- Shows the prediction algorithm and model information.

### Input Validation
- Checks whether all required fields are entered.
- Validates numeric input values.
- Displays an error message when an input is missing or invalid.

## 7. Project Structure

The project contains the following files and folders:

```text
Cardio-Score/
│
├── app.py
│
├── LR_ALGORITHM.pkl
│
├── requirements.txt
│
├── Procfile
│
└── templates/
    │
    └── index.html
```

### File Description

**app.py**

This is the main Python application file. It:
- Creates the Flask application.
- Loads the trained Logistic Regression model.
- Defines the expected input features.
- Receives patient information from the HTML form.
- Converts the input values into numeric data.
- Creates a Pandas DataFrame in the model's expected feature order.
- Generates the prediction.
- Displays the result on the dashboard.

**LR_ALGORITHM.pkl**

This file contains the saved, trained Logistic Regression model. The Flask application loads this file to generate predictions.

**requirements.txt**

This file contains the Python packages and their specified versions required by the project.

**Procfile**

This file contains the command used by a compatible deployment platform to start the application.

```text
web: gunicorn app:app
```

**templates/index.html**

This file contains the webpage structure, input form, dashboard layout, CSS styling, and prediction result display.

## 8. How the Project Works

The application follows these steps:

1. The user opens the Cardio-Score website.
2. The dashboard displays the patient information form.
3. The user enters all 15 required input values.
4. The user clicks the **Assess Heart Attack Risk** button.
5. The information is submitted to the Flask backend.
6. Flask validates the entered values.
7. The input values are converted into a Pandas DataFrame.
8. The trained Logistic Regression model processes the input.
9. The model generates a predicted class.
10. The prediction result is displayed on the dashboard.

## 9. Installation and Setup

Follow these steps to run the project on your local computer.

### Step 1: Clone the GitHub Repository

Open your terminal or command prompt and execute:

```bash
git clone YOUR_REPOSITORY_URL
```

Replace `YOUR_REPOSITORY_URL` with your actual GitHub repository link.

### Step 2: Open the Project Folder

```bash
cd Cardio-Score
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install Required Packages

```bash
pip install -r requirements.txt
```

### Step 6: Run the Flask Application

```bash
python app.py
```

### Step 7: Open the Website

Open your browser and visit:

```text
http://127.0.0.1:5000
```

The Cardio-Score dashboard will appear in your browser.

## 10. Deployment

The project includes a Procfile for deployment using Gunicorn.

The Procfile contains:

```text
web: gunicorn app:app
```

The deployment environment must have the required Python packages installed and all project files available.

Make sure the following files and folders are included:

- `app.py`
- `LR_ALGORITHM.pkl`
- `requirements.txt`
- `Procfile`
- `templates/index.html`

## 11. Learning Outcomes

Through this project, I gained practical knowledge of:

- Python programming and data handling.
- Machine Learning concepts and classification.
- Implementing Logistic Regression using Scikit-learn.
- Loading a saved machine learning model using Pickle.
- Building web applications using Flask.
- Creating dashboards using HTML and CSS.
- Connecting a machine learning model with a web application.
- Handling user input and displaying prediction results.

## 12. Future Improvements

The project can be improved further by:

- Adding additional machine learning algorithms for comparison.
- Improving the dashboard design and user experience.
- Adding prediction history.
- Including more detailed model evaluation results.
- Improving model performance through suitable data preprocessing and validation.

## 13. Disclaimer

This project is developed for **educational and learning purposes only**.

The prediction generated by this application is based on a trained machine learning model. It is not a medical diagnosis, a clinically validated heart disease assessment, or a substitute for professional medical advice.

Please consult a qualified healthcare professional for medical decisions.

## 14. Conclusion

Cardio-Score demonstrates the integration of Machine Learning with web development. By combining Python, Logistic Regression, Flask, Pandas, HTML, and CSS, this project provides a simple web interface for generating predictions from patient health information.

This project helped me understand the practical implementation of a machine learning model in a web-based application.
