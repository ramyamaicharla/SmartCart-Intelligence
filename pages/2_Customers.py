import streamlit as st
import plotly.express as px
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from utils.data_loader import build_master_df

st.set_page_config(page_title="Customer Intelligence", layout="wide")
st.title("👥 Customer Intelligence")

@st.cache_data
def get_data():
    return build_master_df()

df = get_data()

snapshot_date = df['order_purchase_timestamp'].max()

rfm = df.groupby('customer_id').agg(
    Recency=('order_purchase_timestamp', lambda x: (snapshot_date - x.max()).days),
    Frequency=('order_id', 'nunique'),
    Monetary=('payment_value', 'sum')
).reset_index()

scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm[['Recency','Frequency','Monetary']])
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
rfm['Segment'] = kmeans.fit_predict(rfm_scaled)

seg_labels = {
    rfm.groupby('Segment')['Monetary'].mean().idxmax(): 'Champions',
    rfm.groupby('Segment')['Frequency'].mean().idxmax(): 'Loyal Customers',
    rfm.groupby('Segment')['Recency'].mean().idxmin(): 'Recent Customers',
    rfm.groupby('Segment')['Recency'].mean().idxmax(): 'At Risk'
}
rfm['Segment_Label'] = rfm['Segment'].map(seg_labels).fillna('Others')

col1, col2 = st.columns(2)

with col1:
    seg_count = rfm['Segment_Label'].value_counts().reset_index()
    fig1 = px.pie(seg_count, values='count', names='Segment_Label',
                  title="Customer Segments (RFM)", hole=0.4,
                  color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.scatter(rfm, x='Recency', y='Monetary', color='Segment_Label',
                      size='Frequency', title="RFM Scatter Plot",
                      color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("Segment Summary")
st.dataframe(rfm.groupby('Segment_Label')[['Recency','Frequency','Monetary']].mean().round(2),
             use_container_width=True)