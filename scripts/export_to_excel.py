import pymysql
import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference

def fetch_from_db():
    conn = pymysql.connect(
        host="127.0.0.1",
        user="root",
        password="arnav123",
        database="sales_db",
        port=3306
    )

    query = "SELECT * FROM sales"
    df = pd.read_sql(query, conn)

    conn.close()
    return df

def create_excel_report(df):
    file_path = "reports/sales_report.xlsx"

    with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
        
        # Sheet 1: Raw Data
        df.to_excel(writer, sheet_name='Raw Data', index=False)

        # Sheet 2: Category Summary
        category_summary = df.groupby('category')['total_value'].sum().reset_index()
        category_summary.to_excel(writer, sheet_name='Category Summary', index=False)

        # Sheet 3: Top Products
        top_products = df.sort_values(by='total_value', ascending=False).head(10)
        top_products.to_excel(writer, sheet_name='Top Products', index=False)

    # 🔥 Add Chart
    wb = load_workbook(file_path)
    ws = wb['Category Summary']

    chart = BarChart()
    chart.title = "Sales by Category"

    data = Reference(ws, min_col=2, min_row=1, max_row=ws.max_row)
    categories = Reference(ws, min_col=1, min_row=2, max_row=ws.max_row)

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    ws.add_chart(chart, "E5")

    wb.save(file_path)

    print("✅ Excel dashboard with chart generated!")

def main():
    print("Fetching data from MySQL...")
    df = fetch_from_db()

    print("Creating Excel dashboard...")
    create_excel_report(df)

if __name__ == "__main__":
    main()