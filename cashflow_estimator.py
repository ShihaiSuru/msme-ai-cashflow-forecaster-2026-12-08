"""
MSME AI Cash Flow Forecaster — Starter Demo
==========================================

Practical working capital estimator and simple cash-flow projector
tailored for Indian Micro, Small and Medium Enterprises.

Considers:
- Sales / receivables cycle (common 45-90 day delays)
- Expenses / payables
- Approximate GST timing impact
- Mix of UPI vs traditional bank payments

This is a self-contained starter. Extend with real statement parsers
or LLM insights as needed.
"""

from dataclasses import dataclass
from typing import List


@dataclass
class MSMEFinancials:
    monthly_sales: float          # Average monthly sales (INR)
    monthly_expenses: float       # Average monthly operating expenses (INR)
    avg_receivable_days: int      # Average collection period in days
    avg_payable_days: int         # Average payment period to suppliers
    current_cash: float           # Cash + bank balance today
    gst_rate_approx: float = 0.18 # Approximate effective GST rate
    upi_share: float = 0.60       # Share of collections expected via UPI (faster)


def calculate_working_capital(f: MSMEFinancials) -> float:
    """
    Classic working capital requirement adapted for Indian MSME cycles.
    WC = (Receivable days / 30 * monthly sales) + inventory buffer
         - (Payable days / 30 * monthly expenses)
    """
    receivables = (f.avg_receivable_days / 30.0) * f.monthly_sales
    # Simple inventory / WIP buffer (15 days of expenses as proxy)
    inventory_buffer = 0.5 * f.monthly_expenses
    payables = (f.avg_payable_days / 30.0) * f.monthly_expenses

    wc_requirement = receivables + inventory_buffer - payables
    return max(wc_requirement, 0)


def forecast_cash_position(f: MSMEFinancials, days: int = 90) -> List[dict]:
    """
    Simple linear forecast for next N days.
    Adjusts collection speed based on UPI share.
    """
    daily_sales = f.monthly_sales / 30.0
    daily_expenses = f.monthly_expenses / 30.0

    # Effective collection lag reduced by UPI share
    effective_collection_days = f.avg_receivable_days * (1 - 0.4 * f.upi_share)

    projections = []
    cash = f.current_cash

    for day in range(1, days + 1):
        # Approximate daily inflow (lagged)
        if day > effective_collection_days:
            inflow = daily_sales
        else:
            inflow = daily_sales * 0.3  # partial early collections

        # GST outflow approximation every 30 days (simplified)
        gst_outflow = 0
        if day % 30 == 0:
            gst_outflow = daily_sales * 30 * f.gst_rate_approx * 0.6  # net liability proxy

        outflow = daily_expenses + gst_outflow
        cash = cash + inflow - outflow

        projections.append({
            "day": day,
            "cash": round(cash, 2),
            "status": "Healthy" if cash > 0 else "SHORTFALL RISK"
        })

    return projections


def print_report(f: MSMEFinancials):
    print("=" * 50)
    print("MSME AI Cash Flow Snapshot")
    print("=" * 50)

    wc = calculate_working_capital(f)
    print(f"Working Capital Requirement : ₹{wc/100000:.1f} L")

    forecasts = forecast_cash_position(f, 90)

    for label, day in [("30 days", 30), ("60 days", 60), ("90 days", 90)]:
        pos = next(p for p in forecasts if p["day"] == day)
        print(f"Projected Cash ({label:8}) : ₹{pos['cash']/100000:.1f} L  ({pos['status']})")

    # Simple insight
    if f.avg_receivable_days > 45:
        insight = "Receivables aging is high. Prioritize collections or consider invoice discounting."
    elif f.upi_share < 0.4:
        insight = "Increase UPI adoption for faster collections."
    else:
        insight = "Cash cycle looks manageable. Monitor GST payment windows."

    print(f"\nKey Insight: {insight}")
    print("=" * 50)


if __name__ == "__main__":
    # ---- Sample MSME data (edit with real numbers) ----
    sample = MSMEFinancials(
        monthly_sales=1_800_000,      # ₹18 L
        monthly_expenses=1_350_000,   # ₹13.5 L
        avg_receivable_days=55,
        avg_payable_days=30,
        current_cash=450_000,         # ₹4.5 L
        upi_share=0.65
    )

    print_report(sample)
