import json
import os

import joblib
import pandas as pd
from flask import Flask, render_template, request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app = Flask(__name__, template_folder=os.path.join(BASE, "templates"))

model = joblib.load(os.path.join(BASE, "model", "model.joblib"))
with open(os.path.join(BASE, "model", "metrics.json")) as f:
    info = json.load(f)

FEATURES = info["features"]  # ['North America', 'Europe', 'Japan']
FIELDS = ["na", "eu", "jp"]


@app.route("/", methods=["GET", "POST"])
def index():
    hasil, error = None, None
    nilai = {k: "" for k in FIELDS}
    if request.method == "POST":
        try:
            nilai = {k: request.form.get(k, "").strip() for k in FIELDS}
            angka = [float(nilai[k].replace(",", ".")) for k in FIELDS]
            if any(a < 0 for a in angka):
                raise ValueError("negatif")
            X = pd.DataFrame([angka], columns=FEATURES)
            hasil = round(max(float(model.predict(X)[0]), 0.0), 2)
        except ValueError:
            error = "Isi ketiga kolom dengan angka 0 atau lebih (satuan juta kopi)."
    return render_template(
        "index.html",
        hasil=hasil,
        error=error,
        nilai=nilai,
        info=info,
        koef=dict(zip(FEATURES, [round(float(c), 4) for c in model.coef_])),
        intercept=round(float(model.intercept_), 4),
    )


if __name__ == "__main__":
    app.run(debug=True)
