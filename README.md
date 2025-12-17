🩺 Aqua Health Insights

AI-Powered Autoimmune Risk Prediction Dashboard

📌 Overview

Aqua Health Insights is a full-stack machine learning web application designed to assist in interpreting complex medical and clinical data related to autoimmune conditions.

The system allows authenticated users to input structured medical parameters, runs a trained Random Forest model, and provides:

Risk prediction

Confidence score

Explainable AI insights

Feature importance visualization

Downloadable medical report (PDF)

⚠️ This system is intended for educational and decision-support purposes only and does not replace professional medical diagnosis.

🎯 Key Features

🔐 Secure Login System (MySQL authentication)

🧠 Machine Learning Inference

Random Forest Classifier

44 clinical & symptom features

📊 Confidence & Feature Importance Charts

🧾 Explainable AI Output

📄 PDF Medical Report Generation

🧩 Section-wise Input Form (Accordion UI)

🎨 Clean, Healthcare-Focused UI

🏗️ System Architecture
User
 │
 │ Login (MySQL)
 ▼
Flask Web Server
 │
 │ Form Input (44 features)
 ▼
Random Forest Model (baseline_rf.joblib)
 │
 ├─ Prediction (0 / 1)
 ├─ Probability (%)
 ├─ Feature Importance
 │
 ▼
Results Dashboard + PDF Report

🧠 Machine Learning Model

Algorithm: RandomForestClassifier

Library: scikit-learn

Input:

Demographics

Blood parameters

Inflammatory markers

Autoimmune antibodies

Binary symptom indicators (Yes = 1, No = 0)

Output:

0 → Low Risk

1 → High Risk

Probability score (confidence)

The model is loaded using joblib and used strictly for inference (no retraining during runtime).

🧩 Feature Categories

Demographics

Blood Parameters

Inflammation & Immunology

Symptoms

Binary features are captured using dropdowns to ensure consistent and valid inputs.

🛠️ Tech Stack
Layer	Technology
Backend	Flask (Python)
ML	scikit-learn, joblib
Database	MySQL
Frontend	HTML, CSS, Chart.js
PDF Reports	ReportLab
Auth	Session-based login
📁 Project Structure
aqua_health_dashboard/
│
├── app.py
├── requirements.txt
├── README.md
│
├── model/
│   └── baseline_rf.joblib
│
├── templates/
│   ├── login.html
│   ├── form.html
│   └── result.html
│
└── static/
    ├── style.css
    └── report.pdf

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/AyushChoudhary931/Mini-Project-3rd-yr.git
cd aqua-health-dashboard

2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Setup MySQL Database
CREATE DATABASE aqua_health;
USE aqua_health;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    password VARCHAR(50)
);

INSERT INTO users (username, password)
VALUES ('admin', 'admin123');


Update MySQL credentials in app.py if required.

5️⃣ Run the Application
python app.py


Open browser:

http://127.0.0.1:5000


Login using:

Username: admin
Password: admin123

📊 Visual Outputs

Confidence donut chart

Feature importance bar chart

Patient summary panel

Downloadable PDF report

These components improve interpretability and trust in ML predictions.

🔐 Security Note

Passwords are stored in plain text for simplicity.

In production, password hashing (bcrypt) should be used.

🚀 Future Enhancements

Password hashing & role-based access

SHAP-based per-patient explanations

Cloud deployment (Railway / Render)

Multilingual support

Doctor-style narrative reports

📜 Disclaimer

This project is an academic and educational implementation.
It is not a certified medical diagnostic tool.

👨‍💻 Author

Ayush Choudhary
Machine Learning & AI Enthusiast

⭐ Final Note

This project demonstrates:

End-to-end ML deployment

Explainable AI principles

Secure web application design

Real-world healthcare relevance
