import os
import pickle
import secrets

import numpy as np
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_bcrypt import Bcrypt
from flask_login import (LoginManager, UserMixin,
                         login_user, login_required, logout_user)
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Length, ValidationError

# App
app = Flask(__name__, template_folder='templates')

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-fixed-secret-key-change-me')

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    'DATABASE_URL', 'sqlite:///loan_eligibility.db'
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Extensions
db     = SQLAlchemy(app)
bcrypt = Bcrypt(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'      # redirect here if @login_required fails
login_manager.login_message_category = 'info'


# Models
class User(db.Model, UserMixin):
    id       = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20),  nullable=False, unique=True)
    password = db.Column(db.String(255), nullable=False)


# Login manager callback
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# Create DB tables
with app.app_context():
    db.create_all()


# Load ML model
try:
    model = pickle.load(open('model.pkl', 'rb'))
except FileNotFoundError:
    model = None
    print("WARNING: model.pkl not found — /predict will return an error.")


# Forms
class RegisterForm(FlaskForm):
    username = StringField(
        validators=[InputRequired(), Length(min=4, max=20)],
        render_kw={"placeholder": "Username"}
    )
    password = PasswordField(
        validators=[InputRequired(), Length(min=4, max=20)]
    )
    submit = SubmitField("Register")

    def validate_username(self, username):
        if User.query.filter_by(username=username.data).first():
            raise ValidationError(
                "That username already exists. Please choose a different one."
            )


class LoginForm(FlaskForm):
    username = StringField(
        validators=[InputRequired(), Length(min=4, max=20)],
        render_kw={"placeholder": "Username"}
    )
    password = PasswordField(
        validators=[InputRequired(), Length(min=4, max=20)]
    )
    submit = SubmitField("Login")


# Routes
@app.route('/')
def home():
    return render_template('home.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user)
            return redirect(url_for('predict'))
        flash('Invalid username or password.', 'danger')
    return render_template('login.html', form=form)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))


@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(
            form.password.data
        ).decode('utf-8')
        new_user = User(username=form.username.data, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        flash('Account created! Please log in.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)


@app.route('/predict', methods=['GET', 'POST'])
@login_required
def predict():
    if request.method == 'POST':
        if model is None:
            return render_template(
                'predict.html',
                prediction_text='Model not loaded. Please add model.pkl.'
            )

        field_names = [
            'Gender', 'Married', 'Dependents', 'Education',
            'Self_Employed', 'applicantincome', 'coapplicantincome',
            'loanamount', 'loanamountterm', 'credit_history', 'property_area'
        ]
        try:
            int_features = [float(request.form.get(f) or 0) for f in field_names]
            final_features = [np.array(int_features)]
            prediction = model.predict(final_features)

            if prediction[0] == 0:
                result = "Sorry 😔 You are not eligible for a loan."
            else:
                result = "Congratulations! 🎉 You are eligible for a loan."

        except Exception as e:
            result = f"Prediction error: {e}"

        return render_template('predict.html', prediction_text=result)

    return render_template('predict.html')


# Entry Point
if __name__ == '__main__':
    app.run(debug=True, port=5001)