"""
Streamlit dashboard for the AI Financial Advisor.

This frontend calls the Flask backend API for analytics and Gemini-based
advice, and renders interactive Plotly charts for financial visualization.
"""

from __future__ import annotations

import os
from typing import Any, Dict

import pandas as pd
import requests
import streamlit as st

from utils.charts import (
    debt_ratio_indicator,
    goal_progress_indicator,
    income_expense_pie,
    savings_progress_bar,
)


BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")


def _post_json(path: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    url = f"{BACKEND_URL.rstrip('/')}/{path.lstrip('/')}"
    try:
        resp = requests.post(url, json=payload, timeout=30)
        resp.raise_for_status()
        return resp.json()
    except Exception as exc:  # noqa: BLE001
        st.error(f"Error calling backend at {url}: {exc}")
        return {}


def main() -> None:
    st.set_page_config(
        page_title="AI Financial Advisor",
        page_icon="💹",
        layout="wide",
    )

    st.title("AI Financial Advisor")
    st.caption(
        "Interactive financial health analysis, goal planning, and AI-generated advice. "
        "This tool provides educational guidance and is not a substitute for "
        "professional financial advice."
    )

    with st.sidebar:
        st.header("User Inputs")

        income = st.number_input(
            "Monthly Income",
            min_value=0.0,
            value=5000.0,
            step=100.0,
        )
        expenses = st.number_input(
            "Monthly Expenses",
            min_value=0.0,
            value=3000.0,
            step=100.0,
        )
        savings = st.number_input(
            "Current Savings",
            min_value=0.0,
            value=10000.0,
            step=500.0,
        )
        debt = st.number_input(
            "Outstanding Debt",
            min_value=0.0,
            value=5000.0,
            step=500.0,
        )

        st.markdown("---")

        goal = st.text_input("Financial Goal", value="Build emergency fund")
        target_amount = st.number_input(
            "Goal Amount",
            min_value=0.0,
            value=15000.0,
            step=500.0,
        )
        years = st.number_input(
            "Time Horizon (years)",
            min_value=0.0,
            value=3.0,
            step=0.5,
        )

        st.markdown("---")
        submitted = st.button("Run Analysis & Generate Advice", type="primary")

    if not submitted:
        st.info("Enter your details on the left and click **Run Analysis & Generate Advice**.")
        return

    col1, col2 = st.columns(2)

    with st.spinner("Analyzing your financial profile..."):
        analysis_resp = _post_json(
            "/analyze_finances",
            {
                "income": income,
                "expenses": expenses,
                "savings": savings,
                "debt": debt,
            },
        )

        goal_resp = _post_json(
            "/goal_planner",
            {
                "goal": goal,
                "target_amount": target_amount,
                "years": years,
            },
        )

        ratios = analysis_resp.get("financial_ratios") or {}

        ai_resp = _post_json(
            "/ai_advice",
            {
                "income": income,
                "expenses": expenses,
                "savings": savings,
                "debt": debt,
                "ratios": ratios,
                "goal": goal,
                "target_amount": target_amount,
                "years": years,
            },
        )

    with col1:
        st.subheader("Financial Health Report")

        if analysis_resp:
            ratios_df = pd.DataFrame(
                [
                    {
                        "Savings Rate": ratios.get("savings_rate", 0),
                        "Expense Ratio": ratios.get("expense_ratio", 0),
                        "Debt-to-Income": ratios.get("debt_to_income_ratio", 0),
                    }
                ]
            ).T
            ratios_df.columns = ["Value"]
            st.dataframe(ratios_df.style.format({"Value": "{:.2%}"}))

            summary = analysis_resp.get("analysis_summary", {})
            st.markdown("**Summary**")
            st.write(summary.get("summary", ""))

            with st.expander("Budget Suggestions", expanded=True):
                st.write(summary.get("budget_suggestions", ""))

            with st.expander("Debt Strategies", expanded=False):
                st.write(summary.get("debt_strategies", ""))

            with st.expander("Savings Plan", expanded=False):
                st.write(summary.get("savings_plan", ""))
        else:
            st.warning("No analysis data available.")

        st.subheader("Goal Planning Strategy")
        if goal_resp:
            st.metric(
                "Monthly Saving Required",
                f"{goal_resp.get('monthly_saving_required', 0):,.2f}",
            )
            gp = goal_resp.get("goal_plan", {})
            st.markdown("**Goal Summary**")
            st.write(gp.get("summary", ""))
            st.markdown("**Goal Strategy**")
            st.write(gp.get("strategy", ""))
        else:
            st.warning("No goal planning data available.")

    with col2:
        st.subheader("Interactive Visualizations")

        income_chart = income_expense_pie(income, expenses, savings)
        st.plotly_chart(income_chart, use_container_width=True)

        savings_fig = savings_progress_bar(savings, target_amount)
        st.plotly_chart(savings_fig, use_container_width=True)

        dti_ratio = ratios.get("debt_to_income_ratio", 0.0)
        debt_fig = debt_ratio_indicator(dti_ratio)
        st.plotly_chart(debt_fig, use_container_width=True)

        goal_fig = goal_progress_indicator(savings, target_amount)
        st.plotly_chart(goal_fig, use_container_width=True)

        st.subheader("AI Generated Advice")
        advice_text = ai_resp.get("gemini_generated_advice") if ai_resp else ""
        if advice_text:
            st.markdown(advice_text)
        else:
            st.warning("No AI advice available. Check that the backend AI service is configured.")


if __name__ == "__main__":
    main()

