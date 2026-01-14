This project focuses on analyzing food delivery order data to understand demand patterns, revenue distribution, and market potential across cities.
The objective is to demonstrate how SQL-based analytics and structured guesstimation can support data-driven market expansion decisions, which closely aligns with consulting and analytics work at firms like ZS Associates.

The project is designed as an analytics deployment, not a full-stack application.

🎯 Business Problem

How can a food delivery platform estimate demand and revenue potential across cities to guide market expansion and strategic decisions?

🧠 Approach

Generated realistic synthetic food order data to simulate real-world demand patterns

Deployed the data into a SQLite database using the command-line interface

Performed SQL-based analysis to:

Evaluate demand and revenue by city

Calculate average order value (AOV)

Analyze monthly order trends

Identify repeat customers (retention signals)

Applied structured guesstimation techniques to estimate revenue potential for new markets

Built a Streamlit dashboard to visually communicate insights to non-technical stakeholders

🛠️ Tools & Technologies

Python – Synthetic data generation, dashboard logic

SQLite – Data storage and SQL analytics

SQL – Aggregations, grouping, filtering, subqueries

Streamlit – Interactive analytics dashboard

Pandas – Data handling for dashboard visualizations

📂 Project Structure
food-delivery-demand-analysis/
│
├── data/
│   ├── raw/
│   │   └── food_orders.csv
│   └── processed/
│
├── sql/
│   ├── schema.sql
│   └── analysis_queries.sql
│
├── scripts/
│   └── generate_food_orders.py
│
├── insights/
│   └── insights_summary.txt
│
├── food_delivery_analysis.db
├── app.py
└── README.md

📊 Key Analyses Performed

Demand & Revenue by City

Average Order Value (AOV) Analysis

Monthly Order Trend Analysis

Repeat Customer Identification

Market Sizing & Revenue Estimation

🧮 Guesstimation Logic

To estimate revenue potential for a new city, the following assumptions were used:

Average orders per user per month: 4

Average order value: ₹350

Estimated active users: 10,000

Estimated Monthly Revenue:

10,000 × 4 × 350 = ₹1.4 crore


Note: These are assumption-based estimates, not exact predictions.

📈 Streamlit Dashboard

The Streamlit dashboard visualizes:

KPIs (total orders, AOV, total revenue)

Revenue and demand by city

Monthly order trends

Repeat customer count

Interactive revenue estimation using guesstimates

▶️ Run the Dashboard
pip install streamlit pandas
streamlit run app.py

🔍 Key Insights

Metro cities contribute the highest overall revenue driven by strong order volume

Some cities exhibit higher AOV but lower order frequency, indicating premium markets

Monthly order trends show stable demand throughout the year

Repeat customers form a significant portion of platform activity

📌 Recommendations

Prioritize expansion in high-revenue cities

Use targeted promotions to increase order frequency in high-AOV markets

Leverage retention strategies for repeat customers to improve lifetime value