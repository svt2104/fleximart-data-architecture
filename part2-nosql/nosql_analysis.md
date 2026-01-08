# NoSQL Analysis for FlexiMart

## Section A: Limitations of RDBMS

Traditional relational databases work well for structured and consistent data, but they struggle in dynamic scenarios like a product catalog with diverse items. Each product type may have unique attributes—for example, laptops have RAM and processor details, while shoes have size and color. In a relational model, this requires either many optional columns or multiple tables, which makes the schema complex and rigid. Adding new product types frequently forces schema changes, which can be time-consuming and error-prone. Additionally, storing customer reviews with multiple ratings, comments, and timestamps as separate tables results in complicated joins, reducing query performance and making nested data management cumbersome. In short, relational databases are limited when handling heterogeneous, evolving, and hierarchical data.

## Section B: NoSQL Benefits

MongoDB solves these challenges through its flexible, document-based structure. Each product can be stored as a single document, and different attributes can be added without altering the schema, allowing for a variety of product types. Customer reviews can be embedded directly within the product document as arrays of objects, making it easier to read, update, and aggregate reviews without joins. MongoDB also supports horizontal scaling, which means data can be distributed across multiple servers to handle growth in product volume or user traffic. Overall, MongoDB provides a more natural, scalable, and efficient way to manage diverse and nested product data compared to relational databases.

## Section C: Trade-offs

Despite its advantages, MongoDB has trade-offs. First, it lacks strong transactional support compared to MySQL, which can be a concern when multiple operations must succeed together. Second, enforcing strict data consistency and integrity is harder, since there are no rigid foreign key constraints. This can lead to potential data anomalies if not carefully managed. While MongoDB is flexible and scalable, these trade-offs should be considered when designing critical systems.

