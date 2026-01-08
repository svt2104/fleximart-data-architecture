import pandas as pd
import csv
import re
import os
import pymysql
from urllib.parse import quote_plus

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "A-2-customers.csv")
CLEANED_DATA_PATH =  os.path.join(BASE_DIR, "..", "data", "A-2-customers_cleaned_test.csv")

# df_1_orig_cust = pd.read_csv(DATA_PATH)

# # Handling missing values 
# df_1_mv = df_1_orig_cust.drop_duplicates()

# # Standardise phone numbers
# df_1_spn = df_1_mv.dropna().copy()


# def format_india_number(phone):
#     # Remove all non-numeric characters except '+'
#     digits = re.sub(r'\D', '', phone)
    
#     # If it starts with 0 or 91, strip them to get the 10-digit base
#     if digits.startswith('0'):
#         digits = digits[1:]
#     elif digits.startswith('91') and len(digits) > 10:
#         digits = digits[2:]
        
#     return f"+91{digits[-10:]}"

# # Calling function to standardise the phone number
# df_1_spn['phone'] = df_1_spn['phone'].apply(format_india_number)

# #Changing the date format 
# df_1_df = df_1_spn

# df_1_df['registration_date'] = pd.to_datetime(df_1_df['registration_date'], errors='coerce', dayfirst=True)

# df_1_df['registration_date'] = df_1_df['registration_date'].dt.strftime('%Y-%m-%d')

# # Creating automatic surrogate key
# df_1_sk = df_1_df

# # 2. Add an auto-incrementing ID column starting from 1
# # df.insert(position, column_name, values)
# df_1_sk.insert(0, 'customer_sk', range(1, len(df_1_sk)+1))

# df_1_cleaned = df_1_sk

# # 3. Save the updated table
# df_1_cleaned.to_csv(CLEANED_DATA_PATH, index=False)

# PRODUCT_DATA_PATH = os.path.join(BASE_DIR, "..", "data", "A-2-products.csv")
CLEANED_PRODUCT_DATA_PATH = os.path.join(BASE_DIR, "..", "data", "A-2-products_cleaned.csv")
# df_2_orig_prod = pd.read_csv(r'C:\assignments\Assign-2\Originals\A-2-products.csv')

# df_2_mv = df_2_orig_prod.drop_duplicates()

# df_2_cn = df_2_mv.dropna().copy()

# df_2_cn['category'] = df_2_cn['category'].str.strip().str.title()

# df_2_pn = df_2_cn

# df_2_pn['product_name'] = df_2_pn['product_name'].str.strip()

# df_2_sk = df_2_pn

# df_2_sk.insert(0, 'products_sk', range(1, len(df_2_sk)+1))

# df_2_cleaned = df_2_cn

# # 3. Save the updated table
# df_2_cleaned.to_csv(CLEANED_PRODUCT_DATA_PATH, index=False)


SALES_DATA_PATH =  os.path.join(BASE_DIR, "..", "data", "A-2-sales.csv")
CLEANED_SALES_DATA_PATH = os.path.join(BASE_DIR, "..", "data", "A-2-sales_cleaned.csv")

# df_3_orig_sale = pd.read_csv(SALES_DATA_PATH)

# df_3_mv = df_3_orig_sale.drop_duplicates()

# df_3_spn = df_3_mv.dropna().copy()

# df_3_df = df_3_spn


# # 2. Convert the 'transaction_date' column to datetime objects
# # 'format="mixed"' allows parsing multiple formats in the same column
# # 'dayfirst=True' prioritizes dd-mm-yyyy over mm-dd-yyyy if ambiguous
# df_3_df['transaction_date'] = pd.to_datetime(
#     df_3_df['transaction_date'], 
#     format='mixed', 
#     dayfirst=True, 
#     errors='coerce')


# # 3. Format the datetime objects back to strings in 'yyyy-mm-dd' format
# df_3_df['transaction_date'] = df_3_df['transaction_date'].dt.strftime('%Y-%m-%d')




# df_3_sk = df_3_df

# # 2. Add an auto-incrementing ID column starting from 1
# # df.insert(position, column_name, values)
# df_3_sk.insert(0, 'sales_sk', range(1, len(df_3_sk)+1))

# df_3_cleaned = df_3_sk

# # Define a function to convert IDs
# def convert_id_to_int(id_str):
#     if pd.isna(id_str):
#         return None
#     # Remove leading non-digit characters, then convert to int
#     return int(''.join(filter(str.isdigit, str(id_str))))

# # Apply the function to customer_id and product_id columns
# df_3_cleaned['customer_id_int'] = df_3_cleaned['customer_id'].apply(convert_id_to_int)
# df_3_cleaned['product_id_int'] = df_3_cleaned['product_id'].apply(convert_id_to_int)
# df_3_cleaned['total_amount_final'] = df_3_cleaned['unit_price'] * df_3_cleaned['quantity']

# # # 3. Save the updated table
# df_3_cleaned.to_csv(CLEANED_SALES_DATA_PATH, index=False)



# 1. Database connection details
config = {
    'user': 'root',
    'password': 'Vaibha@m*9876',
    'host': 'localhost',
    'database': 'felximart'
}
try:
    conn = pymysql.connect(
    host="127.0.0.1",
    user="root",
    password="Vaibha@m*9876",
    # database="fleximart",
    port=3306,
    autocommit=True
    )
    cursor = conn.cursor()
    # Establish the connection
    # cnx = mysql.connector.connect(**config)
    # cursor = cnx.cursor()
    # cursor.execute("create database fleximart")
    cursor.execute("USE fleximart")


    
    # cursor.execute("""CREATE TABLE customers (
    #     customer_id INT PRIMARY KEY AUTO_INCREMENT,
    #     first_name VARCHAR(50) NOT NULL,
    #     last_name VARCHAR(50) NOT NULL,
    #     email VARCHAR(100) UNIQUE NOT NULL,
    #     phone VARCHAR(20),
    #     city VARCHAR(50),
    #     registration_date DATE
    # );""")
    # cursor.execute("""CREATE TABLE products (
    #     product_id INT PRIMARY KEY AUTO_INCREMENT,
    #     product_name VARCHAR(100) NOT NULL,
    #     category VARCHAR(50) NOT NULL,
    #     price DECIMAL(10,2) NOT NULL,
    #     stock_quantity INT DEFAULT 0
    # );""")
    # cursor.execute("""CREATE TABLE orders (
    #     order_id INT PRIMARY KEY AUTO_INCREMENT,
    #     customer_id INT NOT NULL,
    #     order_date DATE NOT NULL,
    #     total_amount DECIMAL(10,2) NOT NULL,
    #     status VARCHAR(20) DEFAULT 'Pending',
    #     FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    # );""")
    # cursor.execute("""CREATE TABLE order_items (
    #     order_item_id INT PRIMARY KEY AUTO_INCREMENT,
    #     order_id INT NOT NULL,
    #     product_id INT NOT NULL,
    #     quantity INT NOT NULL,
    #     unit_price DECIMAL(10,2) NOT NULL,
    #     subtotal DECIMAL(10,2) NOT NULL,
    #     FOREIGN KEY (order_id) REFERENCES orders(order_id),
    #     FOREIGN KEY (product_id) REFERENCES products(product_id)
    # );""")

    # customer = pd.read_csv(CLEANED_DATA_PATH)
    # customers = customer.where(pd.notna(customer), None)
    # cursor.executemany(
    # "INSERT INTO customers (customer_id, first_name, last_name, email, phone, city, registration_date) VALUES (%s, %s, %s, %s, %s, %s, %s)",
    # customers[["customer_sk", "first_name", "last_name", "email", "phone", "city", "registration_date"]].values.tolist()
    # )

    # products = pd.read_csv(CLEANED_PRODUCT_DATA_PATH)
    # products = products.where(pd.notna(products), None)
    # cursor.executemany(
    # "INSERT INTO products (product_id, product_name, category, price, stock_quantity) VALUES (%s, %s, %s, %s, %s)",
    # products[["products_sk", "product_name", "category", "price", "stock_quantity"]].values.tolist()
    # )
    cursor.execute("SELECT customer_id FROM customers")
    
    valid_customer_ids = [row[0] for row in cursor.fetchall()]
    cursor.execute("SELECT product_id FROM products")
    valid_product_ids = [row[0] for row in cursor.fetchall()]
    print('nigga', valid_product_ids)
    sales = pd.read_csv(CLEANED_SALES_DATA_PATH)
    sales = sales.where(pd.notna(sales), None)
   
    sales_filtered = sales[sales['customer_id_int'].isin(valid_customer_ids)].copy()
    
    # cursor.executemany("INSERT INTO orders (order_id, customer_id, order_date, total_amount, status) VALUES (%s, %s, %s, %s, %s)", sales_filtered[["sales_sk", "customer_id_int", "transaction_date", "total_amount_final", "status"]].values.tolist())
    sales_filtered = sales[sales['product_id_int'].isin(valid_product_ids)].copy()
    cursor.executemany("INSERT INTO order_items (order_id, product_id, quantity, unit_price, subtotal) VALUES (%s, %s, %s, %s, %s)",
    sales_filtered[["sales_sk", "product_id_int", "quantity", "unit_price", "total_amount_final"]].values.tolist())

    print("Connection established successfully!")

    cursor.close()
    conn.close()
except Exception as err:
    print(f"Error: {err}")

   
