"""
Gemini AI integration service.

This module wraps calls to Google Gemini 2.0 Flash (or compatible model)
to generate structured financial advice based on a user's financial profile
and computed analytics.

The API key is read from the environment (e.g. via a .env file loaded
by the application entrypoint). Do not hardcode secrets in code.
"""

from __future__ import annotations

import os
from typing import Any, Dict

import google.generativeai as genai


GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME", "gemini-2.0-flash")


def _configure_client() -> None:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Configure it in your environment or .env file."
        )
    genai.configure(api_key=api_key)


def build_financial_advice_prompt(payload: Dict[str, Any]) -> str:
    """
    Build a structured prompt for Gemini based on financial data.

    Expected payload fields:
        income, expenses, savings, debt, ratios, goal, target_amount, years
    """
    income = payload.get("income", 0)
    expenses = payload.get("expenses", 0)
    savings = payload.get("savings", 0)
    debt = payload.get("debt", 0)
    ratios = payload.get("ratios") or {}
    goal = payload.get("goal") or ""
    target_amount = payload.get("target_amount", 0)
    years = payload.get("years", 0)

    savings_rate = ratios.get("savings_rate")
    expense_ratio = ratios.get("expense_ratio")
    debt_to_income_ratio = ratios.get("debt_to_income_ratio")

    prompt = f"""
You are a conservative, educational personal finance advisor. Provide clear,
actionable, and easy-to-understand guidance. Avoid guaranteeing returns and
avoid giving tax or legal advice. Highlight that users should consider speaking
with a qualified professional for complex decisions.

User financial profile:
- Monthly income: {income:,.2f}
- Monthly expenses: {expenses:,.2f}
- Current savings: {savings:,.2f}
- Outstanding debt: {debt:,.2f}

Key ratios:
- Savings rate (savings / income): {savings_rate}
- Expense ratio (expenses / income): {expense_ratio}
- Debt-to-income ratio (debt / income): {debt_to_income_ratio}

Goal-based planning:
- Goal description: {goal}
- Target amount: {target_amount:,.2f}
- Time horizon (years): {years}

Return your response in the following clearly labeled sections,
optimized for display in a dashboard:

1. Financial Health Summary
   - 2–4 bullet points summarizing the user's current financial situation.

2. Budget Advice
   - 3–6 specific suggestions to optimize spending and improve cash flow.

3. Investment Strategy
   - Explain appropriate high-level investment approaches for this user
     (e.g., emergency fund first, simple diversified portfolios, risk
     considerations, and time horizon alignment).
   - Do NOT recommend specific individual securities; speak in general asset
     classes and diversified options only.

4. Debt Reduction Plan
   - Describe a practical, step-by-step approach to reducing debt, referring
     to snowball or avalanche strategies where useful.

5. Long Term Strategy
   - Provide a long-term roadmap for building financial resilience and
     working toward the stated goal, including periodic review habits.

Use headings matching the section names exactly and short paragraphs/bullets.
Avoid markdown tables.
"""
    return prompt.strip()


def generate_financial_advice(payload: Dict[str, Any]) -> str:
    """
    Call Gemini to generate structured financial advice from the payload.
    Returns markdown/text suitable for rendering in the UI.
    """
    _configure_client()
    prompt = build_financial_advice_prompt(payload)

    model = genai.GenerativeModel(GEMINI_MODEL_NAME)

    response = model.generate_content(prompt)

    # Defensive parsing: google-generativeai returns .text on successful responses.
    text = getattr(response, "text", None)
    if not text and hasattr(response, "candidates"):
        for cand in response.candidates:
            if cand.content and cand.content.parts:
                part_texts = [getattr(p, "text", "") for p in cand.content.parts]
                text = "\n".join(t for t in part_texts if t)
                if text:
                    break

    if not text:
        raise RuntimeError("Gemini did not return any text content.")

    return text

