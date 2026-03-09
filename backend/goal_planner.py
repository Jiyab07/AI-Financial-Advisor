"""
Goal-based financial planning module.

Provides pure functions to compute required savings for a goal and
generate a narrative plan that can be combined with AI-generated advice.
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Dict


@dataclass
class GoalInputs:
    goal: str
    target_amount: float
    years: float


@dataclass
class GoalPlanResult:
    inputs: GoalInputs
    monthly_saving_required: float
    summary: str
    strategy: str

    def to_dict(self) -> Dict:
        return {
            "inputs": asdict(self.inputs),
            "monthly_saving_required": self.monthly_saving_required,
            "summary": self.summary,
            "strategy": self.strategy,
        }


def compute_monthly_saving_required(target_amount: float, years: float) -> float:
    """
    Compute the required monthly saving to reach a goal.
    The formula ignores investment returns for simplicity and transparency.
    """
    months = max(years, 0) * 12
    if months <= 0:
        return 0.0
    return round(target_amount / months, 2)


def _goal_summary(inputs: GoalInputs, monthly_required: float) -> str:
    if inputs.years <= 0:
        return (
            "No valid time horizon was provided. Define a realistic number of years "
            "to build a structured savings plan for this goal."
        )

    return (
        f"To achieve your goal of '{inputs.goal}' with a target of "
        f"{inputs.target_amount:,.2f} over {inputs.years:.1f} years, you need to "
        f"save approximately {monthly_required:,.2f} per month."
    )


def _goal_strategy(inputs: GoalInputs, monthly_required: float) -> str:
    if monthly_required <= 0:
        return (
            "Specify a positive target amount and realistic time horizon so a "
            "monthly savings plan can be calculated."
        )

    strategy_parts = [
        "Start by allocating the required monthly savings as a fixed line item in "
        "your budget and automate transfers into a dedicated goal account.",
        "If the required monthly saving feels too high, consider extending the time "
        "horizon, breaking the goal into phases, or combining cash savings with "
        "appropriate long-term investments.",
        "Review your progress at least annually and adjust contributions based on "
        "income changes, market conditions, and evolving priorities.",
    ]

    if inputs.years >= 5:
        strategy_parts.append(
            "Given the multi-year horizon, you may be able to introduce a diversified "
            "investment component (aligned with your risk tolerance) to potentially "
            "reduce the required cash savings burden."
        )

    return " ".join(strategy_parts)


def plan_goal(goal: str, target_amount: float, years: float) -> GoalPlanResult:
    """
    Compute the monthly saving requirement and generate a narrative plan.
    """
    inputs = GoalInputs(goal=goal, target_amount=target_amount, years=years)
    monthly_required = compute_monthly_saving_required(target_amount, years)
    summary = _goal_summary(inputs, monthly_required)
    strategy = _goal_strategy(inputs, monthly_required)

    return GoalPlanResult(
        inputs=inputs,
        monthly_saving_required=monthly_required,
        summary=summary,
        strategy=strategy,
    )

