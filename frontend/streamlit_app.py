import streamlit as st


MODULES = {
    "Research Tasks": "Create and track research tasks. Detailed workflow logic will be added later.",
    "Factor Analysis": "Placeholder for factor definition, factor diagnostics, and evaluation results.",
    "Backtest Analysis": "Placeholder for strategy backtests, performance metrics, and trade analysis.",
    "Risk Analysis": "Placeholder for exposure review, drawdown analysis, and risk attribution.",
    "Report Generation": "Placeholder for research summary and report export workflows.",
}


st.set_page_config(
    page_title="Quant Research Agent Platform",
    page_icon="QR",
    layout="wide",
)

st.title("Quant Research Agent Platform")
st.write(
    "A minimal research workspace for agent-assisted investment research. "
    "The current phase provides navigation and placeholders only."
)

selected_module = st.sidebar.selectbox("Module", list(MODULES.keys()))

st.header(selected_module)
st.write(MODULES[selected_module])
