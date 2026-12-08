# MSME AI Cash Flow Forecaster

**AI-powered cash flow forecasting and working capital estimator tailored for Indian MSMEs.**

Helps founders and finance teams of Micro, Small, and Medium Enterprises predict liquidity needs, identify cash shortfalls, and optimize working capital using simple operational data, with awareness of GST cycles and UPI-driven payments.

## The Problem

Indian MSMEs face chronic cash-flow challenges:
- Delayed payments from customers (often 60-90+ days)
- GST input credit timing mismatches
- Irregular UPI and bank inflows
- Limited access to formal working capital
- Lack of real-time visibility into future cash positions

Traditional tools are either too complex (full ERP) or too generic. Most MSME owners track cash in spreadsheets or memory.

## The Solution

This project provides a lightweight, practical starting point for an AI-assisted cash flow system:

1. **Input simple data**: Recent sales, expenses, receivables, payables, and known GST/UPI patterns.
2. **Estimate working capital** needs using classic formulas adapted for Indian payment cycles.
3. **Forecast cash position** over the next 30/60/90 days.
4. **Highlight risks**: Expected shortfalls, GST liability windows, and collection opportunities.
5. **Demo AI layer**: Placeholder for LLM-based insights (e.g., "Your average collection period is 45 days — consider early payment discounts").

Designed as a public demo that showcases practical fintech thinking for the Indian MSME market.

## Features (Starter)

- Working capital requirement calculator
- Simple 90-day cash flow projection
- GST-aware adjustment (approximate)
- UPI vs bank payment mix consideration
- Clear console output with actionable flags
- Easy to extend with real bank/UPI statement parsers or LLM calls

## Usage

```bash
# Clone the repo
git clone https://github.com/ShihaiSuru/msme-ai-cashflow-forecaster-2026-12-08.git
cd msme-ai-cashflow-forecaster-2026-12-08

# Run the demo (requires Python 3.8+)
python cashflow_estimator.py
```

Edit the sample data at the bottom of `cashflow_estimator.py` or pass your own numbers.

## Example Output

```
=== MSME Cash Flow Snapshot ===
Working Capital Requirement: ₹12.4 L
Projected Cash Position (30 days): ₹3.2 L (Healthy)
Projected Cash Position (60 days): ₹-1.1 L (SHORTFALL RISK)
Key Insight: Receivables aging is the primary driver. Focus on collections from top 3 customers.
```

## Roadmap Ideas

- CSV/Excel upload of invoices and bank statements
- Integration with GST portal or UPI transaction APIs (where available)
- LLM-powered narrative summary and recommendations
- Dashboard (Streamlit / Gradio)
- Working capital product recommendations (invoice discounting, etc.)

## Built For

Founders and operators building practical AI cash-flow tools for Indian MSMEs.

---

*Starter project created 2026-12-08.*
