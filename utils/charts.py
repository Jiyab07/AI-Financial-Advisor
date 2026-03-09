"""
Chart utilities using Plotly for the AI Financial Advisor dashboard.
"""

from __future__ import annotations

from typing import Optional

import plotly.graph_objects as go


def income_expense_pie(income: float, expenses: float, savings: float) -> go.Figure:
    """
    Build a pie chart comparing income allocation (expenses, savings, remaining).
    """
    income = max(income, 0)
    expenses = max(expenses, 0)
    savings = max(savings, 0)

    remaining = max(income - expenses - savings, 0)

    labels = ["Expenses", "Savings", "Remaining"]
    values = [expenses, savings, remaining]

    fig = go.Figure(
        data=[
            go.Pie(
                labels=labels,
                values=values,
                hole=0.4,
                textinfo="label+percent",
            )
        ]
    )
    fig.update_layout(
        title="Income Allocation",
        legend_title="Category",
    )
    return fig


def savings_progress_bar(current_savings: float, goal_amount: Optional[float]) -> go.Figure:
    """
    Build a bar or indicator style chart showing savings progress toward a goal.
    """
    current_savings = max(current_savings, 0)
    goal_amount = goal_amount or 0
    goal_amount = max(goal_amount, 0)

    if goal_amount <= 0:
        target = max(current_savings, 1)
    else:
        target = goal_amount

    progress_pct = min(current_savings / target, 1.0) if target > 0 else 0.0

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=progress_pct * 100,
            number={"suffix": "%"},
            title={"text": "Savings Progress"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#2ecc71"},
                "steps": [
                    {"range": [0, 50], "color": "#ffeaa7"},
                    {"range": [50, 80], "color": "#fdcb6e"},
                    {"range": [80, 100], "color": "#55efc4"},
                ],
            },
        )
    )
    return fig


def debt_ratio_indicator(debt_to_income_ratio: float) -> go.Figure:
    """
    Gauge indicator for debt-to-income ratio.
    """
    value_pct = max(debt_to_income_ratio, 0) * 100

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value_pct,
            number={"suffix": "%"},
            title={"text": "Debt-to-Income Ratio"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#e74c3c"},
                "steps": [
                    {"range": [0, 20], "color": "#55efc4"},
                    {"range": [20, 40], "color": "#ffeaa7"},
                    {"range": [40, 60], "color": "#fab1a0"},
                    {"range": [60, 100], "color": "#ff7675"},
                ],
            },
        )
    )
    return fig


def goal_progress_indicator(
    current_savings: float, target_amount: float
) -> go.Figure:
    """
    Simple indicator for goal progress percentage.
    """
    current_savings = max(current_savings, 0)
    target_amount = max(target_amount, 0)

    if target_amount <= 0:
        pct = 0.0
    else:
        pct = min(current_savings / target_amount, 1.0) * 100

    fig = go.Figure(
        go.Indicator(
            mode="number+delta",
            value=pct,
            number={"suffix": "%", "valueformat": ".1f"},
            title={"text": "Goal Completion"},
            delta={"reference": 100, "increasing": {"color": "#2ecc71"}},
        )
    )
    return fig

