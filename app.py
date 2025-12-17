from flask import Flask, render_template, request, redirect, session
from flask_mysqldb import MySQL
import joblib
import numpy as np
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

app = Flask(__name__)
app.secret_key = "aqua_secret"

# ---------------- MYSQL CONFIG ----------------
app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = "root123"   # CHANGE if needed
app.config["MYSQL_DB"] = "aqua_health"

mysql = MySQL(app)

# ---------------- LOAD MODEL ----------------
model = joblib.load("model/baseline_rf(1).joblib")
# ---------------- FEATURES ----------------
FEATURE_GROUPS = {
    "Demographics": ["Age", "Gender", "Sickness_Duration_Months"],
    "Blood Parameters": [
        "RBC_Count","Hemoglobin","Hematocrit","MCV","MCH","MCHC","RDW",
        "Reticulocyte_Count","WBC_Count","Neutrophils","Lymphocytes",
        "Monocytes","Eosinophils","Basophils","PLT_Count","MPV"
    ],
    "Inflammation & Immunology": [
        "ANA","Esbach","MBL_Level","ESR","C3","C4","CRP",
        "Anti-dsDNA","Anti-Sm","Rheumatoid factor","ACPA",
        "Anti-TPO","Anti-Tg","Anti-SMA"
    ],
    "Symptoms": [
        "Low-grade fever","Fatigue or chronic tiredness","Dizziness",
        "Weight loss","Rashes and skin lesions","Stiffness in the joints",
        "Brittle hair or hair loss","Dry eyes and/or mouth",
        "General 'unwell' feeling","Joint pain"
    ]
}

FEATURES = [f for g in FEATURE_GROUPS.values() for f in g]

BINARY_FEATURES = [
    "Gender","ANA","Anti-dsDNA","Anti-Sm","Rheumatoid factor","ACPA",
    "Anti-TPO","Anti-Tg","Anti-SMA","Low-grade fever",
    "Fatigue or chronic tiredness","Dizziness","Weight loss",
    "Rashes and skin lesions","Stiffness in the joints",
    "Brittle hair or hair loss","Dry eyes and/or mouth",
    "General 'unwell' feeling","Joint pain"
]

# ---------------- HELPERS ----------------
def ai_explanation(pred, prob):
    return (
        f"High autoimmune risk predicted with {prob}% confidence."
        if pred == 1 else
        f"Low autoimmune risk predicted with {prob}% confidence."
    )

def get_feature_importance():
    imp = model.feature_importances_
    data = sorted(zip(FEATURES, imp), key=lambda x: x[1], reverse=True)[:10]
    return [i[0] for i in data], [round(i[1]*100,2) for i in data]

def generate_pdf(summary, pred, prob):
    path = "static/report.pdf"
    c = canvas.Canvas(path, pagesize=A4)
    t = c.beginText(40, 800)
    t.setFont("Helvetica", 10)

    t.textLine("Aqua Health Insights – Medical Report")
    t.textLine("")

    for k, v in summary.items():
        t.textLine(f"{k}: {v}")

    t.textLine("")
    t.textLine(f"Prediction: {'High Risk' if pred else 'Low Risk'}")
    t.textLine(f"Confidence: {prob}%")

    c.drawText(t)
    c.save()
    return path

# ---------------- ROUTES ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        cur = mysql.connection.cursor()
        cur.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (u, p)
        )

        if cur.fetchone():
            session["user"] = u
            return redirect("/form")

        return "Invalid login"

    return render_template("login.html")

@app.route("/form", methods=["GET", "POST"])
def form():
    if "user" not in session:
        return redirect("/")

    if request.method == "POST":
        values = [float(request.form[f]) for f in FEATURES]
        X = np.array(values).reshape(1, -1)

        pred = model.predict(X)[0]
        prob = round(model.predict_proba(X).max() * 100, 2)

        explanation = ai_explanation(pred, prob)
        fn, fs = get_feature_importance()

        summary = {
            "Age": values[0],
            "Symptoms Count": sum(
                values[i] for i, f in enumerate(FEATURES)
                if f in BINARY_FEATURES
            ),
            "CRP": values[FEATURES.index("CRP")],
            "ESR": values[FEATURES.index("ESR")]
        }

        pdf = generate_pdf(summary, pred, prob)

        return render_template(
            "result.html",
            prediction=pred,
            probability=prob,
            explanation=explanation,
            feat_names=fn,
            feat_scores=fs,
            patient_summary=summary,
            pdf_path=pdf
        )

    return render_template(
        "form.html",
        feature_groups=FEATURE_GROUPS,
        binary_features=BINARY_FEATURES
    )

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ---------------- START SERVER ----------------
if __name__ == "__main__":
    print("Starting Aqua Health Insights server...")
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)
