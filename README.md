# Loan Eligibility Predictor

A web application that predicts whether a user is eligible for a loan based on various details such as income, education, dependents, and credit history. The application uses a pre-trained Machine Learning model for predictions.

## Features

- **User Authentication:** Secure user registration and login functionalities using `Flask-Bcrypt` and `Flask-Login`.
- **Loan Prediction:** Uses a Machine Learning model (`scikit-learn`'s AdaBoost/Decision Tree) to evaluate loan applications and predict eligibility.
- **Web Interface:** Built using `Flask` and `HTML/CSS` (Jinja2 templates) providing an intuitive interface for users to enter their details and get instant feedback.
- **Database:** Stores user credentials securely using `SQLAlchemy` (SQLite by default, compatible with MySQL).

## Technologies Used

- **Backend:** Python, Flask, Flask-SQLAlchemy, Flask-Bcrypt, Flask-Login
- **Machine Learning:** Scikit-learn, NumPy, pickle
- **Frontend:** HTML, CSS, Jinja2 templates
- **Database:** SQLite (default) / MySQL

## Prerequisites

- Python 3.8+
- `pip` (Python Package Installer)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/abhirup004/LoanEligibilityPredictor.git
   cd LoanEligibilityPredictor
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ensure the machine learning model is present:**
   Make sure `model.pkl` is located in the root directory.

## Usage

1. **Run the Flask application:**
   ```bash
   python app.py
   ```

2. **Access the application:**
   Open your web browser and go to `http://127.0.0.1:5001`.

3. **Using the app:**
   - Register a new account.
   - Login with your credentials.
   - Fill out the loan application form with the required details.
   - Click "Predict" to see your loan eligibility status.

## License

This project is open-source and available under the MIT License.
