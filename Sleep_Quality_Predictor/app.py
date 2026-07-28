from flask import Flask, render_template, request, redirect
from flask_cors import CORS
import joblib
import pandas as pd
import sqlite3

app = Flask(__name__)
CORS(app)

# Load trained model
model = joblib.load("model/sleep_model.pkl")
label_encoders = joblib.load("model/label_encoder.pkl")

# Load dataset
df = pd.read_csv("sleep.csv")

target = "Quality of Sleep"
feature_columns = df.drop(columns=["Person ID", target]).columns


# -------------------- HOME --------------------

@app.route("/")
def home():
    return render_template("index.html")


# -------------------- PREDICT --------------------

@app.route("/predict", methods=["POST"])
def predict():

    data = {}

    print(request.form)

    for column in feature_columns:
        value = request.form.get(column)

        if value == "" or value is None:
             return f"Error: '{column}' is empty."

        print(f"{column} = {value}")

        if column in label_encoders:
            le = label_encoders[column]
            value = le.transform([value])[0]
        else:
            value = float(value)

        data[column] = value

    input_df = pd.DataFrame([data])

    prediction = model.predict(input_df)[0]

    return render_template(
        "result.html",
        prediction=prediction
    )

# -------------------- LOGIN --------------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("sleep.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            return redirect("/dashboard")
        else:
            return "Invalid Email or Password"

    return render_template("login.html")


# -------------------- REGISTER --------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("sleep.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(name, email, password) VALUES (?, ?, ?)",
            (name, email, password)
        )

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")

# -------------------- DASHBOARD --------------------

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# -------------------- HISTORY --------------------

@app.route("/history")
def history():
    return render_template("history.html")


# -------------------- RUN APP --------------------

if __name__ == "__main__":
    app.run(debug=True)