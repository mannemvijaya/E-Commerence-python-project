import pandas as pd
import matplotlib.pyplot as plt
#load the data
raw_df = pd.read_csv("ecommerce.csv")

print("First 5 rows:")
print(raw_df.head())

print("\nDataset shape:", raw_df.shape)
print("\nColumns:", raw_df.columns)

# Keep returns separately
returns_df = raw_df[raw_df['Quantity'] < 0]

# Clean dataset for analysis
df = raw_df.dropna()
df = df[df['Quantity'] > 0]
df = df[df['UnitPrice'] > 0]

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
df['Year'] = df['InvoiceDate'].dt.year
df['Month'] = df['InvoiceDate'].dt.month
df['Day'] = df['InvoiceDate'].dt.date

print("\n✅ Data cleaned successfully!")
print("New shape:", df.shape)

#functions

def show_total_revenue():
    print("\n💰 Total Revenue:", round(df['TotalPrice'].sum(), 2))

def show_top_products():
    print("\n🏆 Top 10 Products by Revenue:")
    print(df.groupby('Description')['TotalPrice']
          .sum()
          .sort_values(ascending=False)
          .head(10))

def show_monthly_sales_trend():
    monthly = (
        df.groupby(['Year', 'Month'])['TotalPrice']
        .sum()
        .reset_index()
    )

    # Proper chronological sorting
    monthly['YearMonth'] = pd.to_datetime(
        monthly['Year'].astype(str) + "-" + monthly['Month'].astype(str)
    )
    monthly = monthly.sort_values('YearMonth')

    plt.plot(monthly['YearMonth'], monthly['TotalPrice'], marker='o')
    plt.xticks(rotation=45)
    plt.title("📈 Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.show()

def show_top_customers():
    print("\n👥 Top 10 Customers by Revenue:")
    print(df.groupby('CustomerID')['TotalPrice']
          .sum()
          .sort_values(ascending=False)
          .head(10))

def analyze_two_months(reference_month, direction):
    if direction == "previous":
        months = [reference_month - 2, reference_month - 1]
    else:
        months = [reference_month + 1, reference_month + 2]

    months = [m for m in months if 1 <= m <= 12]

    if not months:
        print("\n❌ Invalid month range.")
        return

    temp = df[df['Month'].isin(months)]

    if temp.empty:
        print("\n❌ No data available.")
        return

    print(f"\n📊 Analysis for Months: {months}")

    print("\n🔥 Highest Demand Product:")
    print(temp.groupby('Description')['Quantity']
          .sum()
          .sort_values(ascending=False)
          .head(1))

    print("\n💰 Most Profitable Product:")
    print(temp.groupby('Description')['TotalPrice']
          .sum()
          .sort_values(ascending=False)
          .head(1))

def show_country_wise_revenue():
    print("\n🌍 Top 10 Countries by Revenue:")
    print(df.groupby('Country')['TotalPrice']
          .sum()
          .sort_values(ascending=False)
          .head(10))

def show_best_sales_day():
    daily = df.groupby('Day')['TotalPrice'].sum()
    print("\n📅 Best Sales Day:", daily.idxmax())
    print("💰 Revenue:", round(daily.max(), 2))

def show_average_order_value():
    aov = df.groupby('InvoiceNo')['TotalPrice'].sum().mean()
    print("\n📊 Average Order Value (AOV):", round(aov, 2))

def show_return_rate():
    total_orders = raw_df.shape[0]
    returned_orders = returns_df.shape[0]
    rate = round((returned_orders / total_orders) * 100, 2)
    print("\n🔄 Return Rate:", rate, "%")

def customer_purchase_frequency():
    print("\n🔁 Top Customers by Purchase Frequency:")
    print(df.groupby('CustomerID')['InvoiceNo']
          .nunique()
          .sort_values(ascending=False)
          .head(10))

def show_monthly_growth():
    monthly = df.groupby(['Year', 'Month'])['TotalPrice'].sum()
    growth = monthly.pct_change() * 100
    print("\n📈 Month-wise Revenue Growth (%):")
    print(growth.round(2))

# 🔹 PROFIT FUNCTION (MODIFIED – NO DF MUTATION)
def show_profit_margin():
    cost_ratio = 0.7
    cost = df['TotalPrice'] * cost_ratio
    profit = df['TotalPrice'] - cost

    total_profit = round(profit.sum(), 2)
    margin = round((total_profit / df['TotalPrice'].sum()) * 100, 2)

    print("\n Total Profit:", total_profit)
    print("Profit Margin:", margin, "%")

def customer_segmentation():
    spend = df.groupby('CustomerID')['TotalPrice'].sum()

    segments = pd.cut(
        spend,
        bins=[0, 1000, 5000, spend.max()],
        labels=['Low Value', 'Medium Value', 'High Value']
    )

    print("\n Customer Segmentation:")
    print(segments.value_counts())


while True:
    print("\n========== E-COMMERCE DATA ANALYSIS MENU ==========")
    print("1. Total Revenue")
    print("2. Top 10 Products")
    print("3. Monthly Sales Trend")
    print("4. Top Customers")
    print("5. Month-wise Product Analysis")
    print("6. Country-wise Revenue")
    print("7. Best Sales Day")
    print("8. Average Order Value")
    print("9. Return Rate")
    print("10. Purchase Frequency")
    print("11. Monthly Growth")
    print("12. Profit & Margin")
    print("13. Customer Segmentation")
    print("14. Exit")

    choice = input("\nEnter your choice (1-14): ")

    if choice == '1':
        show_total_revenue()
    elif choice == '2':
        show_top_products()
    elif choice == '3':
        show_monthly_sales_trend()
    elif choice == '4':
        show_top_customers()
    elif choice == '5':
        try:
            m = int(input("Enter reference month (1-12): "))
            if 1 <= m <= 12:
                d = input("Type 'previous' or 'next': ").lower()
                analyze_two_months(m, d)
            else:
                print(" Invalid month.")
        except ValueError:
            print(" Enter a valid number.")
    elif choice == '6':
        show_country_wise_revenue()
    elif choice == '7':
        show_best_sales_day()
    elif choice == '8':
        show_average_order_value()
    elif choice == '9':
        show_return_rate()
    elif choice == '10':
        customer_purchase_frequency()
    elif choice == '11':
        show_monthly_growth()
    elif choice == '12':
        show_profit_margin()
    elif choice == '13':
        customer_segmentation()
    elif choice == '14':
        print("\n Exiting system. Thank you!")
        break
    else:
        print("\n Invalid choice.")
