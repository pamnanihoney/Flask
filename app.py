from flask import Flask, render_template, request
import csv

app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return render_template("index.html")

# Form route (GET + POST)
@app.route("/form", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        number = request.form.get("number")
        return render_template("form.html", name=name, email=email, number=number, submitted=True)
    return render_template("form.html", submitted=False)

# Data route (reading CSV)
@app.route("/data")
def data():
    products = []
    with open("data.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            products.append(row)
    return render_template("data.html", products=products)

if __name__ == "__main__":
    app.run(debug=True)
