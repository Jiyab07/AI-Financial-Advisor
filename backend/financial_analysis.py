"""
Financial analysis module for AI Financial Advisor.

Provides pure functions to compute core financial metrics and
generate rule-based human-readable summaries. This module is
framework-agnostic so it can be reused by different frontends
or services.
"""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Dict


@dataclass
class FinancialInputs:
    income: float
    expenses: float
    savings: float
    debt: float


@dataclass
class FinancialRatios:
    savings_rate: float
    expense_ratio: float
    debt_to_income_ratio: float

    def to_dict(self) -> Dict[str, float]:
        return asdict(self)


@dataclass
class FinancialAnalysisResult:
    inputs: FinancialInputs
    ratios: FinancialRatios
    summary: str
    budget_suggestions: str
    debt_strategies: str
    savings_plan: str

    def to_dict(self) -> Dict:
        return {
            "inputs": asdict(self.inputs),
            "ratios": self.ratios.to_dict(),
            "summary": self.summary,
            "budget_suggestions": self.budget_suggestions,
            "debt_strategies": self.debt_strategies,
            "savings_plan": self.savings_plan,
        }


def _safe_ratio(numerator: float, denominator: float) -> float:
    if denominator <= 0:
        return 0.0
    return round(numerator / denominator, 4)


def compute_financial_ratios(inputs: FinancialInputs) -> FinancialRatios:
    """
    Compute key financial ratios from the given inputs.
    """
    savings_rate = _safe_ratio(inputs.savings, inputs.income)
    expense_ratio = _safe_ratio(inputs.expenses, inputs.income)
    debt_to_income_ratio = _safe_ratio(inputs.debt, inputs.income)

    return FinancialRatios(
        savings_rate=savings_rate,
        expense_ratio=expense_ratio,
        debt_to_income_ratio=debt_to_income_ratio,
    )


def _summarize_financial_health(ratios: FinancialRatios) -> str:
    parts = []

    # Savings rate
    if ratios.savings_rate >= 0.2:
        parts.append(
            "Your savings rate is strong (20% or higher). This positions you well for "
            "building wealth and handling unexpected expenses."
        )
    elif ratios.savings_rate >= 0.1:
        parts.append(
            "Your savings rate is moderate (10–20%). Increasing savings slightly can "
            "accelerate progress toward your financial goals."
        )
    else:
        parts.append(
            "Your savings rate is low (below 10%). Consider prioritizing savings to "
            "build an emergency fund and support future goals."
        )

    # Expense ratio
    if ratios.expense_ratio <= 0.6:
        parts.append(
            "Your expense level appears manageable relative to income. Maintain this "
            "discipline while monitoring lifestyle inflation."
        )
    elif ratios.expense_ratio <= 0.8:
        parts.append(
            "Your expenses consume a large share of income. Review discretionary "
            "spending and look for ways to optimize recurring costs."
        )
    else:
        parts.append(
            "Your expenses are very high relative to income, which may create cash "
            "flow stress. Consider aggressive budgeting and cost reductions."
        )

    # Debt-to-income
    if ratios.debt_to_income_ratio <= 0.2:
        parts.append(
            "Your debt-to-income ratio is low, giving you flexibility for saving and "
            "investing."
        )
    elif ratios.debt_to_income_ratio <= 0.4:
        parts.append(
            "Your debt-to-income ratio is moderate. Prioritize paying down high-interest "
            "debt while maintaining consistent savings."
        )
    else:
        parts.append(
            "Your debt-to-income ratio is high. Focus on debt reduction strategies to "
            "reduce risk and free up future cash flow."
        )

    return " ".join(parts)


def _budget_improvement_suggestions(inputs: FinancialInputs, ratios: FinancialRatios) -> str:
    suggestions = []

    if ratios.expense_ratio > 0.7:
        suggestions.append(
            "Target lowering your expense ratio below 70% of income by cutting "
            "non-essential spending, renegotiating recurring bills, and avoiding "
            "new fixed commitments."
        )
    else:
        suggestions.append(
            "Maintain your current expense discipline and periodically review your "
            "budget to capture additional efficiencies."
        )

    if ratios.savings_rate < 0.2:
        suggestions.append(
            "Aim to gradually increase your savings rate toward 20% of income by "
            "automating transfers to savings or investment accounts right after payday."
        )

    if inputs.income > 0 and inputs.expenses < inputs.income:
        surplus = inputs.income - inputs.expenses
        suggestions.append(
            f"Based on your inputs, you have an estimated monthly surplus of "
            f"{surplus:,.2f}. Consider allocating this intentionally between savings, "
            "debt repayment, and investments."
        )

    return " ".join(suggestions)


def _debt_management_strategies(inputs: FinancialInputs, ratios: FinancialRatios) -> str:
    if inputs.debt <= 0:
        return (
            "You currently report no outstanding debt. Continue prioritizing savings "
            "and investing while avoiding high-interest borrowing."
        )

    strategies = [
        "List all debts with balances, interest rates, and minimum payments. "
        "Ensure you make at least the minimum payment on every account.",
        "Use either a debt snowball (paying off the smallest balances first for "
        "motivation) or debt avalanche (prioritizing the highest interest rates "
        "to minimize cost) strategy.",
    ]

    if ratios.debt_to_income_ratio > 0.4:
        strategies.append(
            "Because your debt-to-income ratio is elevated, consider temporarily "
            "directing more of your surplus cash flow toward debt repayment before "
            "increasing lifestyle spending."
        )

    strategies.append(
        "Avoid taking on new high-interest debt and consider consolidating high-rate "
        "balances into lower-interest products if fees and terms are favorable."
    )

    return " ".join(strategies)


def _savings_improvement_plan(inputs: FinancialInputs, ratios: FinancialRatios) -> str:
    plan = []

    if ratios.savings_rate < 0.1:
        plan.append(
            "Start by building a basic emergency fund of 1–3 months of essential "
            "expenses, then grow toward 3–6 months as your situation stabilizes."
        )
    else:
        plan.append(
            "Continue strengthening your emergency fund (typically 3–6 months of "
            "essential expenses) while directing additional savings toward long-term goals."
        )

    if inputs.income > 0:
        target_savings = inputs.income * 0.2
        plan.append(
            f"A practical benchmark is saving around 20% of your monthly income "
            f"(~{target_savings:,.2f}) across cash savings and investments, adjusted "
            "for your risk tolerance and goals."
        )

    plan.append(
        "Automate savings transfers shortly after income hits your account and review "
        "progress at least quarterly to make adjustments."
    )

    return " ".join(plan)


def analyze_financial_profile(
    income: float, expenses: float, savings: float, debt: float
) -> FinancialAnalysisResult:
    """
    High-level helper to compute ratios and generate descriptive analysis.
    """
    inputs = FinancialInputs(
        income=income,
        expenses=expenses,
        savings=savings,
        debt=debt,
    )
    ratios = compute_financial_ratios(inputs)

    summary = _summarize_financial_health(ratios)
    budget_suggestions = _budget_improvement_suggestions(inputs, ratios)
    debt_strategies = _debt_management_strategies(inputs, ratios)
    savings_plan = _savings_improvement_plan(inputs, ratios)

    return FinancialAnalysisResult(
        inputs=inputs,
        ratios=ratios,
        summary=summary,
        budget_suggestions=budget_suggestions,
        debt_strategies=debt_strategies,
        savings_plan=savings_plan,
    )

