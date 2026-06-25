# 🛒 SmartCart Intelligence
### AI-Powered E-Commerce Analytics Platform

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-red)
![Groq AI](https://img.shields.io/badge/Groq_AI-Llama3.3-green)
![Scikit-learn](https://img.shields.io/badge/ML-Scikit--learn-orange)
![Dataset](https://img.shields.io/badge/Dataset-Olist_Brazil-yellow)

---

## 🎯 Project Overview

**SmartCart Intelligence** is a professional-grade AI-powered e-commerce analytics platform built on the real-world **Olist Brazilian E-Commerce dataset** (100K+ orders). This project combines **data analytics, machine learning, and generative AI** to deliver actionable business insights through an interactive dashboard.

> Built as a portfolio project to demonstrate end-to-end data analytics + AI integration skills.

---

## 🚀 Dashboard Pages

| Page | Tech Used | What It Does |
|------|-----------|--------------|
| 📊 **Sales Dashboard** | Plotly, Pandas | Revenue trends, monthly analysis, top categories |
| 👥 **Customer Intelligence** | KMeans, Scikit-learn | RFM Segmentation — Champions, Loyal, At-Risk customers |
| ⭐ **Reviews & Sentiment** | WordCloud, Matplotlib | Ratings analysis, word clouds, sentiment trends |
| 🤖 **AI Insights Engine** | Groq API, Llama 3.3 | Ask business questions, get AI-powered analysis |
| 🔮 **What-If Simulator** | Pandas, Groq API | Simulate discount & delivery scenarios with AI recommendations |

---

## 🛠️ Tech Stack

- **Language:** Python 3.11
- **Dashboard:** Streamlit
- **AI Engine:** Groq API — Llama 3.3 70B Versatile
- **Machine Learning:** Scikit-learn — KMeans Clustering
- **Data Processing:** Pandas, NumPy
- **Visualization:** Plotly, Matplotlib, WordCloud
- **Dataset:** Olist Brazilian E-Commerce (Kaggle)
- **Environment:** python-dotenv

---

## 📁 Project Structure

```
smartcart-intelligence/
├── app.py                  # Main homepage
├── pages/
│   ├── 1_Sales.py         # Sales Dashboard
│   ├── 2_Customers.py     # Customer Intelligence (RFM + KMeans)
│   ├── 3_Reviews.py       # Reviews & Sentiment Analysis
│   ├── 4_AI_Insights.py   # AI Insights Engine
│   └── 5_Simulator.py     # What-If Simulator
├── utils/
│   ├── data_loader.py     # Data loading & merging Olist CSVs
│   └── groq_api.py        # Groq AI API integration
├── data/                  # Olist dataset CSV files
├── .env                   # API keys (not uploaded to GitHub)
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup & Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/smartcart-intelligence.git
cd smartcart-intelligence

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create .env file
GROQ_API_KEY=your_groq_api_key_here

# 5. Add Olist dataset CSVs to /data folder
# Download from: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

# 6. Run the app
streamlit run app.py
```

---

## 🔑 Environment Variables

Create `.env` file in root folder:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get your **free API key** at: [console.groq.com](https://console.groq.com)

---

## 📊 Dataset Info

- **Source:** [Olist Brazilian E-Commerce — Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- **Size:** 100,000+ real orders
- **Period:** 2016 — 2018
- **Files Used:** orders, customers, payments, reviews, products, sellers, category translations

---

## 💡 Key Highlights

- ✅ Real-world dataset — 100K+ orders analyzed
- ✅ Machine Learning — RFM + KMeans Customer Segmentation
- ✅ Generative AI — Groq Llama 3.3 70B integration
- ✅ Interactive What-If business scenario simulator
- ✅ 5 fully functional dashboard pages
- ✅ Professional portfolio-grade project

---

## 👩‍💻 Author

**Ramya** — Aspiring Data Analyst & AI Developer
📍 Hyderabad, India
- 🔗 [LinkedIn](https://www.linkedin.com/in/maicharlaramya/)
- 🐙 [GitHub](https://github.com/ramyamaicharla)

---

⭐ **If you found this project helpful, please give it a star!**


