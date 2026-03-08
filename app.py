from flask import Flask, request, jsonify, render_template_string
from decision.response_engine import generate_response
from decision.risk_engine import assess_risk
from decision.problem_engine import identify_problem
from nlp.intent_classifier import predict_intent as classify_intent
from decision.severity_engine import assess_severity
from decision.distress_engine import assess_distress
from decision.problem_engine import identify_problem
from flask import render_template



app = Flask(__name__)



# -----------------------------
# CHAT ENDPOINT
# -----------------------------

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(silent=True) or {}
        user_input = data.get("message", "")

        # Input validation
        if not user_input or not user_input.strip():
            return jsonify({
                "response": "Please describe your symptoms so I can assist you safely."
            })

        # AI Pipeline
        intent, confidence = classify_intent(user_input)
        severity, _ = assess_severity(user_input)
        distress, _ = assess_distress(user_input)
        problem_category, _ = identify_problem(user_input)
        risk = assess_risk(intent, confidence, severity, distress, problem_category, user_input)

        response = generate_response(user_input, intent, risk, problem_category)

        return jsonify({
            "response": response,
            "analysis": {
                "intent": intent,
                "confidence": float(confidence),
                "severity": severity,
                "distress": distress,
                "problem_category": problem_category,
                "risk_level": risk
            }
        })

    except Exception as e:
        # Fail-safe medical safety response
        return jsonify({
            "response": (
                "⚠️ I’m unable to process your request safely at the moment. "
                "For any medical concerns, please consult a qualified healthcare professional."
                "\n\n⚕️ Disclaimer: This AI is a medical safety assistant and not a licensed doctor."
            ),
            "error": str(e)
        }), 500





# -----------------------------
# UI
# -----------------------------
# -----------------------------
# HOME PAGE
# -----------------------------
@app.route("/", methods=["GET"])
def home():
    return render_template("home.html")


# -----------------------------
# ASSESSMENT PAGE (Main AI UI)
# -----------------------------
@app.route("/assess", methods=["GET"])
def assess_page():
    return render_template("assess.html")


# -----------------------------
# ABOUT PAGE
# -----------------------------
@app.route("/about", methods=["GET"])
def about_page():
    return render_template("about.html")


# -----------------------------
if __name__ == "__main__":
    app.run(debug=False)
