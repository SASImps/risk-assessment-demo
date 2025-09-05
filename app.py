import streamlit as st
import random

st.set_page_config(page_title="AI Risk Assessment Demo", layout="centered")

st.title("🤖 AI-Powered Risk Assessment (Demo)")
st.write("This is a prototype version of your risk assessment agency’s product.")

# --- User Input ---
company_name = st.text_input("Company Name")
industry = st.selectbox("Industry", ["Finance", "Retail", "Technology", "Healthcare", "Other"])
size = st.selectbox("Company Size", ["Small", "Medium", "Large"])

if st.button("Run Risk Assessment"):
    st.subheader(f"Risk Assessment Report for {company_name}")

    # --- Mock Risk Scores ---
    financial_risk = random.randint(1, 10)
    cyber_risk = random.randint(1, 10)
    operational_risk = random.randint(1, 10)

    total_score = (financial_risk + cyber_risk + operational_risk) / 3

    # Risk Level
    if total_score < 4:
        risk_level = "Low"
        color = "🟢"
    elif total_score < 7:
        risk_level = "Medium"
        color = "🟡"
    else:
        risk_level = "High"
        color = "🔴"

    # --- Display Results ---
    st.metric("Financial Risk (1-10)", financial_risk)
    st.metric("Cybersecurity Risk (1-10)", cyber_risk)
    st.metric("Operational Risk (1-10)", operational_risk)

    st.success(f"Overall Risk Level: {color} {risk_level}")

    # --- Recommendations ---
    st.subheader("Recommendations")
    if risk_level == "Low":
        st.write("✅ Business is stable. Continue monitoring risks quarterly.")
    elif risk_level == "Medium":
        st.write("⚠️ Moderate risks detected. Improve compliance & update cybersecurity protocols.")
    else:
        st.write("🚨 High risk! Immediate action required: Conduct full audit, update IT security, and review financial exposure.")

st.caption("Demo version - AI logic can be expanded with real data & integrations.")
