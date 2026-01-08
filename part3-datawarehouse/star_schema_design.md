# FlexiMart Star Schema Design Documentation

## Section 1: Schema Overview

To analyze historical sales for FlexiMart, we have designed a **star schema**. This schema organizes the data around a central **fact table** containing measurable events (sales) and several **dimension tables** describing the context (dates, products, customers).

---

### Fact Table: `fact_sales`

**Grain:** Each row represents a single line item in an order, i.e., one product sold per order.  

**Business Process:** Captures sales transactions including quantity, price, discount, and total revenue.  

**Measures (Numeric Facts):**
- `quantity_sold`: Number of units sold in this line item  
- `unit_price`: Price of the product at the time of sale  
- `discount_amount`: Any discount applied to the line item  
- `total_amount`: Calculated as `(quantity_sold × unit_price) - discount_amount`  

**Foreign Keys:**
- `date_key` → References `dim_date`  
- `product_key` → References `dim_product`  
- `customer_key` → References `dim_customer`  

---

### Dimension Table: `dim_date`

**Purpose:** Allows analysis across time (daily, monthly, quarterly, yearly).  

**Type:** Conformed dimension (can be reused across multiple fact tables if needed).  

**Attributes:**
- `date_key` (PK): Surrogate key in `YYYYMMDD` format  
- `full_date`: Actual calendar date  
- `day_of_week`: Name of the day (Monday, Tuesday, etc.)  
- `month`: Numeric month (1–12)  
- `month_name`: Name of the month  
- `quarter`: Quarter of the year (Q1, Q2, Q3, Q4)  
- `year`: Year (e.g., 2023, 2024)  
- `is_weekend`: Boolean flag to indicate weekends  

---

### Dimension Table: `dim_product`

**Purpose:** Stores details about each product for reporting and grouping.  

**Attributes:**
- `product_key` (PK): Surrogate key  
- `product_id`: Original product identifier from source system  
- `product_name`: Name of the product  
- `category`: Product category (e.g., Electronics, Furniture)  
- `brand`: Brand name if available  
- `unit_price`: Standard unit price  
- `current_stock`: Current inventory level  

This table allows analysis such as revenue by category, brand, or individual product.

---

### Dimension Table: `dim_customer`

**Purpose:** Holds customer details to enable segmentation and behavioral analysis.  

**Attributes:**
- `customer_key` (PK): Surrogate key  
- `customer_id`: Original ID from operational system  
- `first_name` / `last_name`: Customer name  
- `email`: Contact email  
- `phone`: Phone number  
- `city` / `state` / `country`: Geographic location  
- `registration_date`: When the customer first registered  

With this dimension, we can answer questions like which customers are most profitable, or how new customers compare to returning ones.

---

### Summary

The schema is designed as a **classic star schema**: one central fact table (`fact_sales`) surrounded by dimension tables (`dim_date`, `dim_product`, `dim_customer`). This structure is optimized for queries, aggregations, and analytics, supporting reports on sales trends, customer behavior, and product performance.


## Section 2: Design Decisions

The fact table is defined at the **transaction line-item level**, meaning each row represents a single product sold in an order. This granularity allows detailed analysis of sales patterns for individual products, as well as flexibility to aggregate data at higher levels, such as per order, per customer, or per category.  

**Surrogate keys** are used for all dimension tables instead of natural keys from the source system. This ensures uniqueness, avoids dependency on business identifiers that may change, and improves query performance.  

This design supports **drill-down and roll-up operations** effectively. Analysts can roll up daily sales to monthly, quarterly, or yearly totals using the date dimension. Similarly, they can drill down from category-level revenue to individual product or customer-level insights. The star schema simplifies joins and aggregation, making reporting faster and easier to maintain.  




## Section 3: Sample Data Flow

To illustrate how a transaction moves from the source system to the data warehouse, consider the following example:

**Source Transaction:**
- Order ID: 101  
- Customer: John Doe  
- Product: Laptop  
- Quantity: 2  
- Unit Price: ₹50,000  

**Transformed into the Data Warehouse:**

**fact_sales Table:**
```json
{
  "date_key": 20240115,
  "product_key": 5,
  "customer_key": 12,
  "quantity_sold": 2,
  "unit_price": 50000,
  "total_amount": 100000
}

dim_date Table:

{
  "date_key": 20240115,
  "full_date": "2024-01-15",
  "day_of_week": "Monday",
  "month": 1,
  "month_name": "January",
  "quarter": "Q1",
  "year": 2024,
  "is_weekend": false
}

dim_customer Table:

{
  "customer_key": 12,
  "customer_name": "John Doe",
  "email": "john.doe@example.com",
  "phone": "+91-9876543210",
  "city": "Mumbai",
  "registration_date": "2023-06-20"
}
```