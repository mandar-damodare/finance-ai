import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="Enterprise Finance AI",
    layout="wide",
    page_icon="📈"
)

# =====================================================
# CUSTOM CSS (Corporate Blue Theme)
# =====================================================
st.markdown("""
<style>
.main {
    background-color: #F5F8FC;
}
h1, h2, h3 {
    color: #0A3D91;
}
.stButton>button {
    background-color: #0A3D91;
    color: white;
    border-radius: 8px;
}
.metric-card {
    padding: 15px;
    background: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================
st.sidebar.title("🏢 Enterprise Finance AI")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Chat AI", "Analyze Company", "Compare Stocks",
        "PDF Report Analyzer"]
)

# =====================================================
# DASHBOARD HOME
# =====================================================
if page == "Dashboard":

    st.title("📊 Executive Dashboard")

    c1, c2, c3 = st.columns(3)

    c1.metric("Companies Covered", "500+")
    c2.metric("Reports Indexed", "12,000+")
    c3.metric("AI Models Online", "4")

    st.subheader("Market Snapshot")

    df = pd.DataFrame({
        "Sector": ["IT", "Banking", "Energy", "FMCG", "Auto"],
        "Score": [82, 76, 88, 71, 69]
    })

    fig = px.bar(df, x="Sector", y="Score", title="Sector Opportunity Score")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Broker Consensus")

    df2 = pd.DataFrame({
    "Company": ["Reliance", "Infosys", "TCS"],
    "Target Price": [3200, 1800, 4500],
    "Upside %": [14, 11, 9],
    "Rating": ["Buy", "Buy", "Hold"]
    })

    st.dataframe(df2, use_container_width=True)

# =====================================================
# CHAT PAGE
# =====================================================
elif page == "Chat AI":

    st.title("💬 Ask Finance AI")

    question = st.text_area("Ask anything")

    if st.button("Ask AI"):

        with st.spinner("Thinking..."):

            r = requests.post(
                f"{API_URL}/chat",
                json={"question": question}
            )

            st.success("Answer Ready")
            st.write(r.json()["answer"])

# =====================================================
# ANALYZE COMPANY
# =====================================================
elif page == "Analyze Company":

    st.title("📈 Analyze Company")

    company = st.text_input("Enter company name")

    if st.button("Analyze"):

        with st.spinner("Analyzing..."):

            r = requests.post(
                f"{API_URL}/analyze",
                json={"company": company}
            )

            st.subheader(f"Analysis: {company}")
            st.write(r.json()["analysis"])

# =====================================================
# COMPARE STOCKS
# =====================================================
elif page == "Compare Stocks":

    st.title("⚖ Compare Companies")

    c1, c2 = st.columns(2)

    with c1:
        company1 = st.text_input("Company 1")

    with c2:
        company2 = st.text_input("Company 2")

    if st.button("Compare"):

        with st.spinner("Comparing..."):

            r = requests.post(
                f"{API_URL}/compare",
                json={
                    "company1": company1,
                    "company2": company2
                }
            )

            st.subheader("Comparison Result")
            st.write(r.json()["comparison"])
elif page == "PDF Report Analyzer":

    st.title("📄 PDF Research Report Analyzer")

    uploaded = st.file_uploader(
        "Upload Broker Report PDF",
        type=["pdf"]
    )

    question = st.text_input(
        "Ask question about report",
        "What is target price?"
    )

    if uploaded:

        with open("temp_report.pdf", "wb") as f:
            f.write(uploaded.read())

        from agents.rag_agent import RAGAgent
        from agents.finance_agent import FinanceAgent

        rag = RAGAgent()
        fa = FinanceAgent()

        context = rag.query_pdf("temp_report.pdf", question)

        answer = fa.extract_target_price(context)

        st.subheader("AI Analysis")
        st.write(answer)