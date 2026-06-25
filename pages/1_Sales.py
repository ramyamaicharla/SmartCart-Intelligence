import streamlit as st
import plotly.express as px
from utils.data_loader import build_master_df

st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("📊 Sales Dashboard")

@st.cache_data
def get_data():
    return build_master_df()

df = get_data()

col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Total Revenue", f"R$ {df['payment_value'].sum():,.0f}")
col2.metric("🛒 Total Orders", f"{df['order_id'].nunique():,}")
col3.metric("📦 Avg Order Value", f"R$ {df['payment_value'].mean():.2f}")
col4.metric("⭐ Avg Rating", f"{df['review_score'].mean():.2f} / 5")

st.divider()

monthly = df.groupby('order_month')['payment_value'].sum().reset_index()
fig1 = px.bar(monthly, x='order_month', y='payment_value',
              title="Monthly Revenue Trend",
              labels={'payment_value':'Revenue (R$)', 'order_month':'Month'},
              color='payment_value', color_continuous_scale='Blues')
st.plotly_chart(fig1, use_container_width=True)

col_a, col_b = st.columns(2)

with col_a:
    cat = df.groupby('product_category_name_english')['payment_value'].sum().nlargest(10).reset_index()
    fig2 = px.bar(cat, x='payment_value', y='product_category_name_english',
                  orientation='h', title="Top 10 Product Categories",
                  color='payment_value', color_continuous_scale='Teal')
    st.plotly_chart(fig2, use_container_width=True)

with col_b:
    state = df.groupby('customer_state')['order_id'].nunique().reset_index()
    state.columns = ['state','orders']
    fig3 = px.bar(state.sort_values('orders', ascending=False).head(10),
                  x='state', y='orders', title="Orders by State",
                  color='orders', color_continuous_scale='Purples')
    st.plotly_chart(fig3, use_container_width=True)

df['order_hour'] = df['order_purchase_timestamp'].dt.hour
hourly = df.groupby('order_hour')['order_id'].count().reset_index()
fig4 = px.line(hourly, x='order_hour', y='order_id',
               title="Peak Order Hours", markers=True,
               labels={'order_hour':'Hour of Day','order_id':'Orders'})
st.plotly_chart(fig4, use_container_width=True)