import pandas as pd
DATA_PATH = "data/"



def load_all_data():
    orders = pd.read_csv(DATA_PATH + "olist_orders_dataset.csv")
    items = pd.read_csv(DATA_PATH + "olist_order_items_dataset.csv")
    products = pd.read_csv(DATA_PATH + "olist_products_dataset.csv")
    customers = pd.read_csv(DATA_PATH + "olist_customers_dataset.csv")
    reviews = pd.read_csv(DATA_PATH + "olist_order_reviews_dataset.csv")
    payments = pd.read_csv(DATA_PATH + "olist_order_payments_dataset.csv")
    sellers = pd.read_csv(DATA_PATH + "olist_sellers_dataset.csv")
    translation = pd.read_csv(DATA_PATH + "product_category_name_translation.csv")

    date_cols = ['order_purchase_timestamp','order_approved_at',
                 'order_delivered_carrier_date','order_delivered_customer_date',
                 'order_estimated_delivery_date']
    for col in date_cols:
        orders[col] = pd.to_datetime(orders[col])

    products = products.merge(translation, on='product_category_name', how='left')

    return orders, items, products, customers, reviews, payments, sellers

def build_master_df():
    orders, items, products, customers, reviews, payments, sellers = load_all_data()

    df = orders.merge(items, on='order_id', how='left')
    df = df.merge(products[['product_id','product_category_name_english']], on='product_id', how='left')
    df = df.merge(customers[['customer_id','customer_state','customer_city']], on='customer_id', how='left')
    df = df.merge(payments[['order_id','payment_value']].groupby('order_id').sum().reset_index(), on='order_id', how='left')
    df = df.merge(reviews[['order_id','review_score','review_comment_message']], on='order_id', how='left')

    df['order_month'] = df['order_purchase_timestamp'].dt.to_period('M').astype(str)
    df['order_year'] = df['order_purchase_timestamp'].dt.year
    df['delivery_days'] = (df['order_delivered_customer_date'] - df['order_purchase_timestamp']).dt.days

    df = df[df['order_status'] == 'delivered'].copy()
    df.dropna(subset=['payment_value'], inplace=True)

    return df