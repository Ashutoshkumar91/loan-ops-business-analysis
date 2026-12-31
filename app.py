import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Enterprise Loan Ops Transformation | BA Case Study", layout="wide")

st.title("🏦 Enterprise Loan Operations Transformation & ROI Model")
st. markdown(
    "**Senior Business Analyst Case Study** | End-to-end **Value Stream Mapping**, "
    "**Financial ROI Simulation**, **SLA Compliance**, and **Governance Framework** "
    "for transitioning branch gold-loan verification from sequential manual queues to parallel digital pre-staging."
)

# Sidebar: Executive Simulation Controls
st. sidebar.header("⚙️ Executive Scenario Simulator")
st. sidebar.markdown("Adjust branch assumptions to model financial & operational impact:")
num_branches = st.sidebar.slider("Number of Branches", 1, 250, 50)
working_days = st.sidebar.slider("Working Days / Month", 20, 26, 25)
avg_ticket_size = st.sidebar.number_input("Avg. Loan Ticket Size (₹)", value=85000, step=5000)
net_interest_margin = st.sidebar.slider("Est. Net Margin / Fee Yield (%)", 1.0, 5.0, 2.5, step=0.1) / 100
impl_cost_per_branch = st.sidebar.number_input("One-Time Digitalization Cost / Branch (₹)", value=15000, step=1000)

# Core Operational Benchmarks (As-Is vs To-Be)
as_is_tat, to_be_tat = 44.5, 26.2
as_is_cbs, to_be_cbs = 18.4, 3.1
as_is_throughput, to_be_throughput = 28, 43
incremental_loans_day = to_be_throughput - as_is_throughput

# Financial Impact Calculations
monthly_extra_loans = incremental_loans_day * working_days * num_branches
monthly_incremental_disbursal = monthly_extra_loans * avg_ticket_size
monthly_incremental_revenue = monthly_incremental_disbursal * net_interest_margin
total_impl_cost = impl_cost_per_branch * num_branches
payback_days = (total_impl_cost / (monthly_incremental_revenue / working_days)) if monthly_incremental_revenue > 0 else 0
annual_roi = ((monthly_incremental_revenue * 12 - total_impl_cost) / total_impl_cost * 100) if total_impl_cost > 0 else 0

# Navigation Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Executive KPIs & Funnel",
    "💰 ROI & Financial Model",
    "📋 BRD & RACI Governance",
    "⚠️ Risk Register & Rollout"
])

with tab1:
    st.subheader("Executive Operational Scorecard")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("End-to-End TAT", f"{to_be_tat} min", f"{to_be_tat - as_is_tat:.1f} min (-41.1%)", delta_color="inverse")
    c2.metric("CBS Queue Bottleneck", f"{to_be_cbs} min", f"{to_be_cbs - as_is_cbs:.1f} min (-83.2%)", delta_color="inverse")
    c3.metric("Daily Branch Throughput", f"{to_be_throughput} loans", f"+{incremental_loans_day} loans (+53.6%)")
    c4.metric("SLA Compliance (<30 min)", "94.2%", "+31.8 pts vs As-Is")

    st.divider()
    col1, col2 = st.columns(2)

    with col1:
        stage_df = pd.DataFrame({
            "Stage": ["KYC & Doc Check", "CBS Entry Queue", "Gold Valuation", "Final Approval"] * 2,
            "Minutes": [12.0, 18.4, 9.1, 5.0, 8.5, 3.1, 9.6, 5.0],
            "Workflow": ["As-Is (Sequential)"] * 4 + ["To-Be (Parallel Pre-Staging)"] * 4
        })
        fig_bar = px.bar(
            stage_df, x="Stage", y="Minutes", color="Workflow", barmode="group",
            title="Value Stream Cycle Time Breakdown (Minutes)", text_auto=True,
            color_discrete_sequence=["#EF553B", "#00CC96"]
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with col2:
        # Waterfall chart showing where the 18.3 minutes were saved
        fig_wf = go.Figure(go.Waterfall(
            orientation="v",
            measure=["absolute", "relative", "relative", "relative", "total"],
            x=["As-Is TAT", "KYC Pre-Staging", "CBS Queue Removal", "Valuation Shift", "To-Be TAT"],
            y=[44.5, -3.5, -15.3, 0.5, 26.2],
            text=["44.5m", "-3.5m", "-15.3m", "+0.5m", "26.2m"],
            textposition="outside",
            connector={"line": {"color": "rgb(63, 63, 63)"}},
        ))
        fig_wf.update_layout(title="TAT Reduction Waterfall Bridge (Minutes)", showlegend=False)
        st.plotly_chart(fig_wf, use_container_width=True)

with tab2:
    st.subheader(f"Financial Impact Simulation ({num_branches} Branches)")
    f1, f2, f3, f4 = st.columns(4)
    f1.metric("Extra Loans / Month", f"{monthly_extra_loans:,}")
    f2.metric("Incremental Revenue / Mo", f"₹{monthly_incremental_revenue / 1e5:.2f} L")
    f3.metric("Total Implementation Cost", f"₹{total_impl_cost / 1e5:.2f} L")
    f4.metric("Est. Payback Period", f"{payback_days:.1f} days", f"Annual ROI: {annual_roi:.0f}%")

    # 12-Month Cumulative Cash Flow Projection
    months = np.arange(1, 13)
    cum_cost = np.full(12, total_impl_cost)
    cum_benefit = months * monthly_incremental_revenue
    net_value = cum_benefit - cum_cost

    roi_df = pd.DataFrame({
        "Month": months,
        "Cumulative Benefit (₹ Lakhs)": cum_benefit / 1e5,
        "Implementation Cost (₹ Lakhs)": cum_cost / 1e5,
        "Net Value (₹ Lakhs)": net_value / 1e5
    })

    fig_roi = px.line(
        roi_df, x="Month",
        y=["Cumulative Benefit (₹ Lakhs)", "Implementation Cost (₹ Lakhs)", "Net Value (₹ Lakhs)"],
        markers=True, title="12-Month Cumulative ROI & Break-Even Curve"
    )
    st.plotly_chart(fig_roi, use_container_width=True)

    csv_export = roi_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "📥 Download Financial Projection (CSV)",
        csv_export, "loan_ops_roi_model.csv", "text/csv"
    )

with tab3:
    st.subheader("Business Requirements Document (BRD) Summary")
    brd_df = pd.DataFrame({
        "Req ID": ["BR-01", "BR-02", "BR-03", "BR-04"],
        "Functional Requirement": [
            "Decouple KYC & document upload into parallel pre-staging prior to CBS slot allocation.",
            "Implement automated stage-wise timestamp logging across KYC, Valuation, CBS, and Approval.",
            "Real-time SLA breach alerts for branch managers when queue time exceeds 5 minutes.",
            "Role-based executive dashboard consolidating daily branch throughput and TAT."
        ],
        "MoSCoW Priority": ["Must-Have", "Must-Have", "Should-Have", "Could-Have"],
        "Target KPI Impact": ["-83% CBS Queue Time", "100% Auditability", "<5 min Peak Wait", "42–45 Loans/Day"]
    })
    st.dataframe(brd_df, use_container_width=True)

    st.subheader("Stakeholder RACI Matrix")
    raci_df = pd.DataFrame({
        "Activity": [
            "As-Is Time & Motion Study",
            "BRD & To-Be Process Sign-off",
            "CBS Pre-Staging UI Update",
            "Branch Staff Training & UAT",
            "Post-Launch KPI Tracking"
        ],
        "Business Analyst": ["R", "R", "C", "C", "R"],
        "Branch Manager": ["C", "A", "I", "A", "I"],
        "IT / CBS Team": ["I", "C", "R", "R", "C"],
        "Regional Ops Head": ["I", "A", "I", "I", "A"]
    })
    st.dataframe(raci_df, use_container_width=True)
    st.caption("R = Responsible | A = Accountable | C = Consulted | I = Informed")

with tab4:
    st.subheader("Implementation Risk & Mitigation Register")
    risk_df = pd.DataFrame({
        "Risk ID": ["R-01", "R-02", "R-03"],
        "Risk Description": [
            "Branch staff resistance to parallel workflow during peak hours.",
            "Temporary CBS latency during digital pre-staging sync.",
            "Incomplete KYC uploads causing downstream rework."
        ],
        "Severity": ["High", "Medium", "High"],
        "Likelihood": ["Medium", "Low", "Medium"],
        "Mitigation Plan": [
            "Run a 2-week pilot in 5 flagship branches with floor champions and quick-reference SOPs.",
            "Schedule batch sync tests off-peak and maintain a manual fallback SOP for downtime.",
            "Enforce mandatory field validation checks before moving records to the CBS queue."
        ]
    })
    st.dataframe(risk_df, use_container_width=True)
