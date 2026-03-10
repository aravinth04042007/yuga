from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import uuid
import os

# IMPORTANT: import class so pickle can find it
from yuga_model import YugaPurityModel

app = Flask(__name__)

model = joblib.load("yuga_model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ml")
def ml():
    tablets = model.ideal_df.columns.tolist()
    return render_template("ml.html", tablets=tablets)


@app.route("/predict", methods=["POST"])
def predict():

    tablet_name = request.form["tablet"]
    file = request.files["file"]

    df = pd.read_csv(file)
    user_values = df.iloc[:, 0].values

    purity, result = model.predict(user_values, tablet_name)

    # save plot
    ideal = model.ideal_df[tablet_name].values

    os.makedirs("static/plots", exist_ok=True)

    filename = f"plot_{uuid.uuid4().hex}.png"
    path = f"static/plots/{filename}"

    plt.figure(figsize=(10,4))
    plt.plot(ideal, label="Ideal")
    plt.plot(user_values[:100], linestyle="dashed", label="Sample")
    plt.legend()
    plt.grid(True)
    plt.savefig(path)
    plt.close()

    return jsonify({
        "purity": purity,
        "result": result,
        "plot": path
    })


if __name__ == "__main__":
    app.run(debug=True)
