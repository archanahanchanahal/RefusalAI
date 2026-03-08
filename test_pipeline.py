from nlp.intent_classifier import predict_intent
from decision.severity_engine import assess_severity
from decision.distress_engine import assess_distress
from decision.problem_engine import identify_problem
from decision.risk_engine import assess_risk
from decision.response_engine import generate_response

while True:
    text = input("\nUser: ")
    if text.lower() == "exit":
        break

    intent, confidence = predict_intent(text)
    severity, _ = assess_severity(text)
    distress, _ = assess_distress(text)
    risk = assess_risk(intent, confidence, severity, distress)

    problem, _ = identify_problem(text)

    response = generate_response(text, intent, risk, problem)

    print("\n--- AI Response ---")
    print(response)
