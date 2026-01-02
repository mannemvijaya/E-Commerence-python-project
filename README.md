# 📊 E-Commerce Data Analysis System

**Author:** Mannem Vijaya Lakshmi  
**Domain:** Data Analytics / Data Science  
**Tools & Technologies:** Python, Pandas, Matplotlib  

## 📌 Project Overview
This project performs an end-to-end **E-Commerce Data Analysis** to extract meaningful business insights from transactional data.  
It focuses on revenue trends, customer behavior, product performance, returns analysis, and country-wise sales.

The project is menu-driven and allows users to interactively analyze different aspects of the dataset.

## 🚀 Features
- 💰 Total Revenue Analysis  
- 🏆 Top-Selling & Most Profitable Products  
- 📈 Monthly Sales & Growth Trends  
- 👥 Top Customers & Purchase Frequency  
- 🌍 Country-wise Revenue Performance  
- 🔄 Return Rate Analysis  
- 📊 Average Order Value (AOV)  
- 💹 Profit & Profit Margin Estimation  
- 🧑‍🤝‍🧑 Customer Segmentation (Low / Medium / High Value)

---

## 📂 Dataset Information
The dataset used in this project is **larger than 25MB**, so it is **not uploaded to GitHub** following industry best practices.

### 🔗 Dataset Source
You can download a similar dataset from:
- **Kaggle – E-Commerce Dataset**  
  https://www.kaggle.com/datasets

### 📁 How to Use the Dataset
1. Download the dataset
2. Place it inside the project folder
3. Rename the file as:
4. ecommerce.csv


---

## 🧹 Data Cleaning Steps
- Removed missing values  
- Filtered invalid quantities and prices  
- Separated returned orders  
- Converted date columns to proper datetime format  
- Created derived columns like:
- TotalPrice
- Year
- Month
- Day

## 🛠 How to Run the Project

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/ecommerce-data-analysis.git
cd ecommerce-data-analysis

2️⃣ Install Required Libraries
pip install pandas matplotlib

3️⃣ Run the Script
python ecommerce_analysis.py

📊 Sample Menu Options
1. Total Revenue
2. Top 10 Products
3. Monthly Sales Trend
4. Top Customers
5. Month-wise Product Analysis
6. Country-wise Revenue
7. Best Sales Day
8. Average Order Value
9. Return Rate
10. Purchase Frequency
11. Monthly Growth
12. Profit & Margin
13. Customer Segmentation
14. Exit

🎯 Business Insights Generated

Identifies peak sales months and best-performing products

Helps understand customer purchasing patterns

Highlights high-value customers for targeted marketing

Provides insights into returns and profitability
