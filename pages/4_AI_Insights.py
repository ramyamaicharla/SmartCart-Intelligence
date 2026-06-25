import streamlit as st
from utils.data_loader import build_master_df
from utils.groq_api import get_ai_insight

st.set_page_config(page_title="AI Insights", layout="wide")
st.title("🤖 AI Insights Engine")
st.caption("Powered by Groq (Llama 3) ✨")

@st.cache_data
def get_data():
    return build_master_df()

df = get_data()

questions = [
    "Why did revenue drop in certain months?",
    "Which product categories need improvement?",
    "What causes low customer ratings?",
    "Which customer segment should we focus on?",
    "How can we reduce delivery delays?"
]

col1, col2 = st.columns([2, 1])

with col1:
    selected_q = st.selectbox("💬 Choose a business question:", questions)
    custom_q = st.text_input("✏️ Or type your own question:")
    final_q = custom_q if custom_q else selected_q

with col2:
    st.info("🤖 **Groq AI (Llama 3)** will analyze your real data and give actionable business insights!")

if st.button("🔍 Generate AI Insight", type="primary", use_container_width=True):
    summary = f"""
- Total Orders: {df['order_id'].nunique():,}
- Total Revenue: R$ {df['payment_value'].sum():,.2f}
- Avg Rating: {df['review_score'].mean():.2f}
- Avg Delivery Days: {df['delivery_days'].mean():.1f}
- Top Category: {df.groupby('product_category_name_english')['payment_value'].sum().idxmax()}
- Worst Rated Category: {df.groupby('product_category_name_english')['review_score'].mean().idxmin()}
- Percentage of 1-star reviews: {(df['review_score']==1).mean()*100:.1f}%
- Top States: {', '.join(df['customer_state'].value_counts().head(3).index.tolist())}
"""
    with st.spinner("Groq AI is analyzing your data... please wait ⏳"):
        insight = get_ai_insight(summary, final_q)

    st.success("✅ Analysis Complete!")
    st.markdown("### 💡 AI Analysis")
    st.write(insight)
    st.divider()
    st.markdown("### 📊 Data Snapshot Used for Analysis")
    st.code(summary)