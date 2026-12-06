import csv
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():

    devices = []

    try:
        with open("contacts.csv", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:
                devices.append({
                    "timestamp": row["Timestamp"],
                    "name": row["Name"],
                    "address": row["Address"],
                    "rssi": row["RSSI"]
                })

    except FileNotFoundError:
        devices = []

    return render_template(
        "base.html",
        devices=devices
    )


if __name__ == "__main__":
    app.run(debug=True)