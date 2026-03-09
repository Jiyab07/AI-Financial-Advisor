"""
Flask backend API for AI Financial Advisor.

Exposes JSON endpoints that wrap the pure analysis modules and Gemini AI
integration. Designed to be consumed by the Streamlit frontend or other
clients.
"""

from __future__ import annotations

import os
from typing import Any, Dict

from flask import Flask, jsonify, request
from flask_cors import CORS

from .financial_analysis import analyze_financial_profile
from .goal_planner import plan_goal
from .gemini_service import generate_financial_advice


def create_app() -> Flask:
    """
    Application factory for the Flask API.
    """
    app = Flask(__name__)
    CORS(app)

    @app.route("/health", methods=["GET"])
    def health() -> Any:
        return jsonify({"status": "ok", "service": "ai-financial-advisor-backend"})

    @app.route("/analyze_finances", methods=["POST"])
    def analyze_finances() -> Any:
        data: Dict[str, Any] = request.get_json(force=True) or {}
        income = float(data.get("income", 0) or 0)
        expenses = float(data.get("expenses", 0) or 0)
        savings = float(data.get("savings", 0) or 0)
        debt = float(data.get("debt", 0) or 0)

        analysis = analyze_financial_profile(
            income=income,
            expenses=expenses,
            savings=savings,
            debt=debt,
        )

        return jsonify(
            {
                "financial_ratios": analysis.ratios.to_dict(),
                "analysis_summary": {
                    "summary": analysis.summary,
                    "budget_suggestions": analysis.budget_suggestions,
                    "debt_strategies": analysis.debt_strategies,
                    "savings_plan": analysis.savings_plan,
                },
            }
        )

    @app.route("/goal_planner", methods=["POST"])
    def goal_planner() -> Any:
        data: Dict[str, Any] = request.get_json(force=True) or {}
        goal = str(data.get("goal") or "").strip()
        target_amount = float(data.get("target_amount", 0) or 0)
        years = float(data.get("years", 0) or 0)

        plan = plan_goal(goal=goal, target_amount=target_amount, years=years)

        return jsonify(
            {
                "monthly_saving_required": plan.monthly_saving_required,
                "goal_plan": {
                    "summary": plan.summary,
                    "strategy": plan.strategy,
                },
            }
        )

    @app.route("/ai_advice", methods=["POST"])
    def ai_advice() -> Any:
        data: Dict[str, Any] = request.get_json(force=True) or {}

        payload: Dict[str, Any] = {
            "income": float(data.get("income", 0) or 0),
            "expenses": float(data.get("expenses", 0) or 0),
            "savings": float(data.get("savings", 0) or 0),
            "debt": float(data.get("debt", 0) or 0),
            "ratios": data.get("ratios") or {},
            "goal": str(data.get("goal") or "").strip(),
            "target_amount": float(data.get("target_amount", 0) or 0),
            "years": float(data.get("years", 0) or 0),
        }

        advice_text = generate_financial_advice(payload)

        return jsonify({"gemini_generated_advice": advice_text})

    return app


def main() -> None:
    """
    Allow running the Flask app directly with `python -m backend.api`
    or `python backend/api.py`.
    """
    app = create_app()
    port = int(os.getenv("FLASK_PORT", "8000"))
    app.run(host="0.0.0.0", port=port, debug=False)


if __name__ == "__main__":
    main()

