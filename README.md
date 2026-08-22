# Quick Commerce Business & Customer Analytics

Analysis of order-level data from a quick commerce operation (India) to understand what drives revenue and customer behavior on razor-thin margins.

## Problem

Quick commerce platforms promise 10-15 minute delivery while operating on thin margins. This project looks at order-level data from a business/data-analyst perspective to understand what actually drives revenue, and where the business is giving margin away.

## Business questions

1. Which cities generate the highest revenue?
2. Do repeat customers spend more than new customers?
3. Does faster delivery correlate with higher order value?
4. Which product categories drive the most revenue?
5. How do discounts affect net revenue?

## Dataset

Simulated but realistic quick commerce order data: order ID, city, customer type (new/repeat), order value, delivery time, product category, payment mode, discount, and an engineered net order value (revenue after discount).

## Approach

Cleaned and checked the data (missing values, duplicates), engineered net order value, then broke performance down by city, customer type, delivery time, and product category.

## Key findings

- Metro cities (Delhi, Mumbai) generate the highest revenue.
- Repeat customers have a higher average order value than new customers.
- Faster deliveries (around 10-12 minutes) correlate with higher spending.
- Grocery is the top-performing category.
- Discounts increase order volume but reduce net revenue per order.

## Recommendations

- Invest in retention programs — repeat customers are worth more per order.
- Hold the sub-12-minute delivery bar in high-demand cities; it correlates with spend.
- Prioritize grocery and daily essentials in inventory planning.
- Re-examine discounting — it is buying volume at the cost of margin.

## Tools

Python, Pandas, Matplotlib.

## Files

- `analysis.py` — full analysis pipeline
- `Figure_1.png` — key revenue visualization
