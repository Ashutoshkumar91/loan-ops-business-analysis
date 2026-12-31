# Enterprise Loan Operations Transformation & ROI Model

A Senior **Business Analyst** portfolio project combining **Value Stream Mapping**, **Financial ROI Modeling**, **BRD & RACI Governance**, and an **Executive Streamlit Dashboard** to optimize branch gold-loan verification workflows.

## Executive Summary
- **Problem:** Sequential manual verification created an **18.4-minute CBS queue bottleneck**, keeping turnaround time (TAT) at **44.5 minutes** and capping branch throughput at **~28 loans/day**.
- **Solution:** Parallel digital pre-staging of KYC/documents before CBS entry, paired with stage-wise timestamp tracking and SLA breach alerts.
- **Measured Impact:**
  - **End-to-End TAT:** 44.5 min → **26.2 min** (-41.1%)
  - **CBS Queue Time:** 18.4 min → **3.1 min** (-83.2%)
  - **Daily Throughput:** ~28 loans → **42–45 loans/day** (+53.6%)

## Key Modules in the Live App
1. **Executive KPIs & Waterfall Bridge:** Stage-by-stage cycle time comparison and TAT reduction waterfall.
2. **Interactive ROI & Break-Even Simulator:** Adjust branch count, ticket size, net yield, and implementation cost to compute monthly incremental revenue, payback period, and 12-month cumulative ROI (with CSV export).
3. **BRD & RACI Governance:** MoSCoW-prioritized Business Requirements mapped to stakeholder responsibilities.
4. **Risk & Mitigation Register:** Operational, technical, and adoption risks with concrete mitigation plans.

## Tech Stack
- **Analytics & Modeling:** Python, Pandas, NumPy
- **Visualization & UI:** Plotly, Streamlit
- **BA Frameworks:** Value Stream Mapping, As-Is / To-Be Process Redesign, MoSCoW Prioritization, RACI Matrix, Financial ROI Modeling
