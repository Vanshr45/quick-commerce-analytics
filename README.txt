Quick Commerce Business & Customer Analytics

Project Overview
----------------
Quick commerce platforms promise ultra-fast delivery (10–15 minutes) while
operating on thin margins. This project analyzes order-level data to understand
revenue drivers, customer behavior, and operational efficiency, with the goal
of supporting better business decisions.

The analysis is performed from the perspective of a Data / Business Analyst
working with a quick commerce company.

Motivation
----------
Quick commerce has grown rapidly in India, especially in metro cities.
I wanted to understand how delivery speed, customer type, product category,
and discounts influence revenue and customer spending. This project was built
to explore these relationships using a data-driven approach.

Business Questions
------------------
The analysis focuses on answering the following questions:

1. Which cities generate the highest revenue?
2. Do repeat customers spend more than new customers?
3. Does faster delivery impact order value?
4. Which product categories contribute the most to revenue?
5. How do discounts affect net revenue?

Dataset
-------
The dataset is a simulated but realistic quick commerce order dataset containing:

- Order ID
- City
- Customer Type (New / Repeat)
- Order Value
- Delivery Time (minutes)
- Product Category
- Payment Mode
- Discount
- Net Order Value (engineered feature)

Net Order Value represents actual revenue after discounts and is used for
profitability-focused analysis.

Tools Used
----------
- Python
- Pandas
- Matplotlib
- VS Code

Analysis Performed
------------------
- Data understanding using shape, info, and describe
- Missing value and duplicate checks
- Feature engineering (Net Order Value)
- City-wise revenue analysis
- Customer behavior analysis (New vs Repeat)
- Delivery time impact analysis
- Product category performance analysis
- Revenue visualization

Key Insights
------------
- Metro cities such as Delhi and Mumbai generate the highest revenue.
- Repeat customers show higher average order value than new customers.
- Faster deliveries (around 10–12 minutes) are associated with higher spending.
- Grocery is the top-performing product category.
- Discounts increase order volume but reduce net revenue per order.

Recommendations
---------------
- Strengthen customer retention programs to increase repeat purchases.
- Maintain sub-12 minute delivery standards in high-demand cities.
- Prioritize grocery and daily essentials in inventory planning.
- Optimize discount strategies based on city-level demand.

Project Structure
-----------------
Quick_Commerce_Analytics/
│
├── analysis.py
├── Figure_1.png
├── README.txt

Conclusion
----------
This project demonstrates a business-first analytics approach by combining
data analysis with clear insights and actionable recommendations. It reflects
how analytics is applied in real-world quick commerce decision-making rather
than academic exercises.
