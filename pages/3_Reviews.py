import streamlit as st
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from utils.data_loader import build_master_df

st.set_page_config(page_title="Reviews & Sentiment", layout="wide")
st.title("⭐ Reviews & Sentiment Analysis")

@st.cache_data
def get_data():
    return build_master_df()

df = get_data()

col1, col2 = st.columns(2)

with col1:
    rating_dist = df['review_score'].value_counts().sort_index().reset_index()
    fig1 = px.bar(rating_dist, x='review_score', y='count',
                  title="Rating Distribution",
                  color='review_score',
                  color_continuous_scale=['#E24B4A','#EF9F27','#FAC775','#97C459','#639922'])
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    delay_rating = df.groupby('review_score')['delivery_days'].mean().reset_index()
    fig2 = px.line(delay_rating, x='review_score', y='delivery_days',
                   title="Delivery Days vs Rating", markers=True)
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("📝 Word Cloud — Negative Reviews (1 & 2 stars)")
bad_reviews = df[df['review_score'] <= 2]['review_comment_message'].dropna()
text = " ".join(bad_reviews.astype(str).tolist())

if text.strip():
    wc = WordCloud(width=800, height=300, background_color='white',
                   colormap='Reds', max_words=100).generate(text)
    fig, ax = plt.subplots(figsize=(10, 3))
    ax.imshow(wc, interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig)

cat_rating = df.groupby('product_category_name_english')['review_score'].mean().nlargest(15).reset_index()
fig3 = px.bar(cat_rating, x='review_score', y='product_category_name_english',
              orientation='h', title="Top Rated Categories",
              color='review_score', color_continuous_scale='Greens')
st.plotly_chart(fig3, use_container_width=True)