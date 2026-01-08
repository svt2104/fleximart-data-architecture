-- warehouse_data.sql

-- ----------------------------
-- dim_date: 30 dates (Jan-Feb 2024)
-- ----------------------------
INSERT INTO dim_date (date_key, full_date, day_of_week, day_of_month, month, month_name, quarter, year, is_weekend) VALUES
(20240101, '2024-01-01', 'Monday', 1, 1, 'January', 'Q1', 2024, TRUE),
(20240102, '2024-01-02', 'Tuesday', 2, 1, 'January', 'Q1', 2024, FALSE),
(20240103, '2024-01-03', 'Wednesday', 3, 1, 'January', 'Q1', 2024, FALSE),
(20240104, '2024-01-04', 'Thursday', 4, 1, 'January', 'Q1', 2024, FALSE),
(20240105, '2024-01-05', 'Friday', 5, 1, 'January', 'Q1', 2024, FALSE),
(20240106, '2024-01-06', 'Saturday', 6, 1, 'January', 'Q1', 2024, TRUE),
(20240107, '2024-01-07', 'Sunday', 7, 1, 'January', 'Q1', 2024, TRUE),
(20240108, '2024-01-08', 'Monday', 8, 1, 'January', 'Q1', 2024, FALSE),
(20240109, '2024-01-09', 'Tuesday', 9, 1, 'January', 'Q1', 2024, FALSE),
(20240110, '2024-01-10', 'Wednesday', 10, 1, 'January', 'Q1', 2024, FALSE),
(20240111, '2024-01-11', 'Thursday', 11, 1, 'January', 'Q1', 2024, FALSE),
(20240112, '2024-01-12', 'Friday', 12, 1, 'January', 'Q1', 2024, FALSE),
(20240113, '2024-01-13', 'Saturday', 13, 1, 'January', 'Q1', 2024, TRUE),
(20240114, '2024-01-14', 'Sunday', 14, 1, 'January', 'Q1', 2024, TRUE),
(20240115, '2024-01-15', 'Monday', 15, 1, 'January', 'Q1', 2024, FALSE),
(20240116, '2024-01-16', 'Tuesday', 16, 1, 'January', 'Q1', 2024, FALSE),
(20240117, '2024-01-17', 'Wednesday', 17, 1, 'January', 'Q1', 2024, FALSE),
(20240118, '2024-01-18', 'Thursday', 18, 1, 'January', 'Q1', 2024, FALSE),
(20240119, '2024-01-19', 'Friday', 19, 1, 'January', 'Q1', 2024, FALSE),
(20240120, '2024-01-20', 'Saturday', 20, 1, 'January', 'Q1', 2024, TRUE),
(20240121, '2024-01-21', 'Sunday', 21, 1, 'January', 'Q1', 2024, TRUE),
(20240122, '2024-01-22', 'Monday', 22, 1, 'January', 'Q1', 2024, FALSE),
(20240123, '2024-01-23', 'Tuesday', 23, 1, 'January', 'Q1', 2024, FALSE),
(20240124, '2024-01-24', 'Wednesday', 24, 1, 'January', 'Q1', 2024, FALSE),
(20240125, '2024-01-25', 'Thursday', 25, 1, 'January', 'Q1', 2024, FALSE),
(20240126, '2024-01-26', 'Friday', 26, 1, 'January', 'Q1', 2024, FALSE),
(20240127, '2024-01-27', 'Saturday', 27, 1, 'January', 'Q1', 2024, TRUE),
(20240128, '2024-01-28', 'Sunday', 28, 1, 'January', 'Q1', 2024, TRUE),
(20240201, '2024-02-01', 'Thursday', 1, 2, 'February', 'Q1', 2024, FALSE),
(20240202, '2024-02-02', 'Friday', 2, 2, 'February', 'Q1', 2024, FALSE),
(20240203, '2024-02-03', 'Saturday', 3, 2, 'February', 'Q1', 2024, TRUE);

-- ----------------------------
-- dim_product: 15 products in 3 categories
-- ----------------------------
INSERT INTO dim_product (product_id, product_name, category, subcategory, unit_price) VALUES
('ELEC001', 'Smartphone', 'Electronics', 'Mobile', 35000),
('ELEC002', 'Laptop', 'Electronics', 'Computers', 55000),
('ELEC003', 'Headphones', 'Electronics', 'Audio', 5000),
('ELEC004', 'Smartwatch', 'Electronics', 'Wearables', 12000),
('HOME001', 'Vacuum Cleaner', 'Home Appliances', 'Cleaning', 8000),
('HOME002', 'Air Purifier', 'Home Appliances', 'Air', 10000),
('HOME003', 'Microwave', 'Home Appliances', 'Kitchen', 6500),
('HOME004', 'Blender', 'Home Appliances', 'Kitchen', 3000),
('SPORT001', 'Treadmill', 'Sports', 'Fitness', 45000),
('SPORT002', 'Dumbbell Set', 'Sports', 'Weights', 7000),
('SPORT003', 'Yoga Mat', 'Sports', 'Accessories', 1500),
('SPORT004', 'Bicycle', 'Sports', 'Outdoor', 20000),
('ELEC005', 'Camera', 'Electronics', 'Photography', 40000),
('HOME005', 'Refrigerator', 'Home Appliances', 'Kitchen', 35000),
('SPORT005', 'Football', 'Sports', 'Outdoor', 2500);

-- ----------------------------
-- dim_customer: 12 customers across 4 cities
-- ----------------------------
INSERT INTO dim_customer (customer_id, customer_name, city, state, customer_segment) VALUES
('CUST001', 'John Doe', 'Mumbai', 'Maharashtra', 'Regular'),
('CUST002', 'Jane Smith', 'Delhi', 'Delhi', 'Premium'),
('CUST003', 'Rahul Kumar', 'Bangalore', 'Karnataka', 'Regular'),
('CUST004', 'Anita Patel', 'Mumbai', 'Maharashtra', 'Premium'),
('CUST005', 'Suresh Reddy', 'Hyderabad', 'Telangana', 'Regular'),
('CUST006', 'Priya Sharma', 'Delhi', 'Delhi', 'Regular'),
('CUST007', 'Amit Singh', 'Bangalore', 'Karnataka', 'Premium'),
('CUST008', 'Rina Das', 'Kolkata', 'West Bengal', 'Regular'),
('CUST009', 'Vikram Joshi', 'Mumbai', 'Maharashtra', 'Regular'),
('CUST010', 'Deepa Nair', 'Bangalore', 'Karnataka', 'Premium'),
('CUST011', 'Neha Mehta', 'Delhi', 'Delhi', 'Regular'),
('CUST012', 'Karan Kapoor', 'Kolkata', 'West Bengal', 'Premium');

-- ----------------------------
-- fact_sales: 40 sales transactions
-- ----------------------------
INSERT INTO fact_sales (date_key, product_key, customer_key, quantity_sold, unit_price, discount_amount, total_amount) VALUES
(20240101, 1, 1, 2, 35000, 0, 70000),
(20240101, 2, 2, 1, 55000, 5000, 50000),
(20240102, 3, 3, 3, 5000, 0, 15000),
(20240103, 4, 4, 2, 12000, 0, 24000),
(20240104, 5, 5, 1, 8000, 500, 7500),
(20240105, 6, 6, 2, 10000, 0, 20000),
(20240106, 7, 7, 1, 6500, 0, 6500),
(20240107, 8, 8, 3, 3000, 0, 9000),
(20240108, 9, 9, 1, 45000, 5000, 40000),
(20240109, 10, 10, 2, 7000, 0, 14000),
(20240110, 11, 11, 1, 1500, 0, 1500),
(20240111, 12, 12, 3, 20000, 0, 60000),
(20240112, 1, 1, 1, 35000, 0, 35000),
(20240113, 2, 2, 2, 55000, 5000, 50000),
(20240114, 3, 3, 1, 5000, 0, 5000),
(20240115, 4, 4, 2, 12000, 0, 24000),
(20240116, 5, 5, 3, 8000, 0, 24000),
(20240117, 6, 6, 2, 10000, 0, 20000),
(20240118, 7, 7, 1, 6500, 0, 6500),
(20240119, 8, 8, 2, 3000, 0, 6000),
(20240120, 9, 9, 1, 45000, 0, 45000),
(20240121, 10, 10, 1, 7000, 0, 7000),
(20240122, 11, 11, 2, 1500, 0, 3000),
(20240123, 12, 12, 1, 20000, 0, 20000),
(20240124, 1, 1, 3, 35000, 0, 105000),
(20240125, 2, 2, 2, 55000, 0, 110000),
(20240126, 3, 3, 1, 5000, 0, 5000),
(20240127, 4, 4, 2, 12000, 0, 24000),
(20240128, 5, 5, 1, 8000, 0, 8000),
(20240201, 6, 6, 2, 10000, 0, 20000),
(20240202, 7, 7, 3, 6500, 0, 19500),
(20240203, 8, 8, 1, 3000, 0, 3000),
(20240201, 9, 9, 2, 45000, 5000, 40000),
(20240202, 10, 10, 1, 7000, 0, 7000),
(20240203, 11, 11, 2, 1500, 0, 3000),
(20240201, 12, 12, 1, 20000, 0, 20000),
(20240202, 1, 1, 2, 35000, 0, 70000),
(20240203, 2, 2, 1, 55000, 5000, 50000),
(20240201, 3, 3, 3, 5000, 0, 15000),
(20240202, 4, 4, 1, 12000, 0, 12000);
