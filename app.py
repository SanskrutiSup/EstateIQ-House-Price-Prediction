from flask import Flask, render_template, request, session
import pickle
import pandas as pd
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-change-me")
# Load our trained ML model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)


@app.route("/")
def home():
    return render_template(
        "index.html",
        history=session.get("history", [])
    )
@app.route("/clear-history", methods=["POST"])
def clear_history():
    session.pop("history", None)

    return render_template(
        "index.html",
        history=[],
        prediction=None
    )



@app.route("/predict", methods=["POST"])
def predict():

    try:
        area = float(request.form["area"])
        bedrooms = int(request.form["bedrooms"])
        bathrooms = int(request.form["bathrooms"])
        location = request.form["location"]

        # Validate house details
        if area <= 0 or area > 10000:
            return render_template(
                "index.html",
                error="Please enter an area between 1 and 10000 sq. ft."
            )

        if bedrooms not in [1, 2, 3, 4]:
            return render_template(
                "index.html",
                error="Please select valid bedrooms."
            )

        if bathrooms not in [1, 2, 3, 4]:
            return render_template(
                "index.html",
                error="Please select valid bathrooms."
            )

        if location not in [
            "Baner", "Wakad", "Hinjewadi",
            "Kothrud", "Hadapsar"
        ]:
            return render_template(
                "index.html",
                error="Please select a valid location."
            )

        # Prepare house data
        new_house = pd.DataFrame({
            "Area": [area],
            "Bedrooms": [bedrooms],
            "Bathrooms": [bathrooms],
            "Location": [location]
        })

        new_house = pd.get_dummies(
            new_house, columns=["Location"], dtype=int
        )

        new_house = new_house.reindex(
            columns=model.feature_names_in_,
            fill_value=0
        )

        # Predict price
        price = model.predict(new_house)[0]

        # Store prediction history
        history = session.get("history", [])

        history.append({
            "area": area,
            "bedrooms": bedrooms,
            "location": location,
            "price": round(float(price), 2)
        })

        session["history"] = history

        return render_template(
            "index.html",
            prediction=round(float(price), 2),
            history=session.get("history", [])
        )

    except (ValueError, TypeError):
        return render_template(
            "index.html",
            error="Invalid input. Please enter valid house details."
        )
if __name__ == "__main__":
    app.run(debug=True)