import streamlit as st
from utils.data_loader import build_master_df
from utils.groq_api import get_ai_insight

st.set_page_config(page_title="What-If Simulator", layout="wide")
st.title("🔮 What-If Simulator")

@st.cache_data
def get_data():
    return build_master_df()

df = get_data()

col1, col2 = st.columns(2)

with col1:
    discount = st.slider("Discount % on Top Category", 0, 50, 10)
    top_cat = df.groupby('product_category_name_english')['payment_value'].sum().idxmax()
    base_rev = df[df['product_category_name_english']==top_cat]['payment_value'].sum()
    volume_boost = 1 + (discount / 10) * 0.15
    new_rev = base_rev * volume_boost * (1 - discount/100)
    st.metric(f"Projected Revenue ({top_cat})",
              f"R$ {new_rev:,.0f}", delta=f"R$ {new_rev - base_rev:,.0f}")

with col2:
    delivery_target = st.slider("Target Delivery Days", 3, 20, 7)
    current_avg = df['delivery_days'].mean()
    current_rating = df['review_score'].mean()
    day_diff = current_avg - delivery_target
    rating_boost = day_diff * 0.05
    projected_rating = min(5.0, current_rating + rating_boost)
    st.metric("Projected Avg Rating",
              f"{projected_rating:.2f} / 5",
              delta=f"+{rating_boost:.2f}" if rating_boost > 0 else f"{rating_boost:.2f}")

if st.button("🤖 Ask Groq AI about this scenario", type="primary"):
    summary = f"""
Scenario: {discount}% discount on {top_cat}, delivery target {delivery_target} days.
Current Revenue: R$ {base_rev:,.2f} → Projected: R$ {new_rev:,.2f}
Current Rating: {current_rating:.2f} → Projected: {projected_rating:.2f}
"""
    with st.spinner("Gemini is analyzing your scenario... ⏳"):
        insight = get_ai_insight(summary, "Is this a good business decision? What are the risks?")
    st.write(insight)