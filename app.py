import streamlit as st

# Configure the page
st.set_page_config(
    page_title="SmartCart Intelligence",
    page_icon="🛒",
    layout="wide"
)

# Main title
st.title("🛒 SmartCart Intelligence")
st.subheader("AI-Powered E-Commerce Analytics Platform")

# Markdown description
st.markdown("""
Welcome! Navigate using the sidebar to explore:
- 📊 **Sales Dashboard** — Revenue trends, category breakdown
- 👥 **Customer Intelligence** — RFM Segmentation
- ⭐ **Reviews & Sentiment** — Ratings analysis, word clouds
- 🤖 **AI Insights** — Groq AI powered business analysis
- 🔮 **What-If Simulator** — Business scenario modeling
""")

# Three columns
col1, col2, col3 = st.columns(3)

col1.info("100K+ Real Orders Analyzed")
col2.success("Groq AI Integrated")
col3.warning("Olist Brazil Dataset")
