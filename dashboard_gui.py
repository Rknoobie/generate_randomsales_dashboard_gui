import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import pandas as pd
import sqlite3

# Load data from SQLite
conn = sqlite3.connect("C:/Users/Seb/Desktop/New folder/sales_data.db")
df = pd.read_sql("SELECT * FROM sales", conn)
conn.close()

# Aggregates
total_sales = df["Total Revenue"].sum()
monthly_sales = df.groupby(df['Date'].astype(str).str[:7])["Total Revenue"].sum().sort_index()
sales_by_region = df.groupby('Region')['Total Revenue'].sum()
top_products = df.groupby("Product")["Total Revenue"].sum().nlargest(5)

# Tkinter window
root = tk.Tk()
root.title("Sales Dashboard")

# Title
ttk.Label(root, text="Sales Dashboard", font=("Arial", 18)).pack(pady=10)
ttk.Label(root, text=f"Total Sales: ${total_sales:,.2f}", font=("Arial", 12)).pack()
ttk.Label(root, text=f"Total Customers: {df['Customer'].nunique()}", font=("Arial", 12)).pack(pady=(0,10))

# Create a notebook (tabbed interface)
notebook = ttk.Notebook(root)
notebook.pack(fill='both', expand=True)

# Monthly Revenue Line Chart
fig1, ax1 = plt.subplots(figsize=(5,3))
ax1.plot(monthly_sales.index, monthly_sales.values, marker='o')
ax1.set_title("Monthly Revenue")
ax1.set_xlabel("Month")
ax1.set_ylabel("Revenue")
fig1.tight_layout()

frame1 = ttk.Frame(notebook)
canvas1 = FigureCanvasTkAgg(fig1, master=frame1)
canvas1.get_tk_widget().pack(fill='both', expand=True)
notebook.add(frame1, text="Monthly Revenue")

# Sales by Region Pie Chart
fig2, ax2 = plt.subplots(figsize=(5,3))
ax2.pie(sales_by_region.values, labels=sales_by_region.index, autopct='%1.1f%%')
ax2.set_title("Sales by Region")
fig2.tight_layout()

frame2 = ttk.Frame(notebook)
canvas2 = FigureCanvasTkAgg(fig2, master=frame2)
canvas2.get_tk_widget().pack(fill='both', expand=True)
notebook.add(frame2, text="Sales by Region")

# Top Products Bar Chart
fig3, ax3 = plt.subplots(figsize=(5,3))
ax3.bar(top_products.index, top_products.values)
ax3.set_title("Top 5 Products by Revenue")
ax3.set_xlabel("Product")
ax3.set_ylabel("Revenue")
fig3.tight_layout()

frame3 = ttk.Frame(notebook)
canvas3 = FigureCanvasTkAgg(fig3, master=frame3)
canvas3.get_tk_widget().pack(fill='both', expand=True)
notebook.add(frame3, text="Top Products")

root.mainloop()