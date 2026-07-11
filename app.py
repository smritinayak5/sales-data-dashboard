"""
Sales Data Dashboard
A Python-based data analysis and visualization dashboard
Author: Smriti Nayak
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import io
import base64

# Page configuration
st.set_page_config(
    page_title="Sales Data Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        padding: 1rem;
        border-bottom: 3px solid #1f77b4;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .metric-value {
        font-size: 2rem;
        font-weight: bold;
        color: #1f77b4;
    }
    .metric-label {
        font-size: 1rem;
        color: #666;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="main-header">📊 Sales Data Dashboard</div>', unsafe_allow_html=True)

# Sidebar
st.sidebar.title("⚙️ Dashboard Controls")

# File upload or sample data
st.sidebar.subheader("📁 Data Source")
uploaded_file = st.sidebar.file_uploader("Upload CSV File", type=['csv'])

use_sample = st.sidebar.checkbox("Use Sample Data", value=True)

@st.cache_data
def load_data(file=None):
    """Load and cache data from CSV file"""
    try:
        if file is not None:
            df = pd.read_csv(file)
        else:
            # Generate sample data if no file uploaded
            df = generate_sample_data()
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

def generate_sample_data():
    """Generate sample sales data for demonstration"""
    np.random.seed(42)
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    
    # Generate sales data with trends and seasonality
    base_sales = 1000
    trend = np.linspace(0, 500, len(dates))
    seasonal = 200 * np.sin(2 * np.pi * np.arange(len(dates)) / 30)
    noise = np.random.normal(0, 100, len(dates))
    
    sales = base_sales + trend + seasonal + noise
    sales = np.maximum(sales, 100)  # Ensure positive sales
    
    # Generate other metrics
    profit_margin = np.random.uniform(0.2, 0.4, len(dates))
    units_sold = np.random.randint(10, 100, len(dates))
    
    # Product categories
    categories = ['Electronics', 'Clothing', 'Books', 'Home & Living', 'Sports']
    
    df = pd.DataFrame({
        'Date': dates,
        'Sales': np.round(sales, 2),
        'Units_Sold': units_sold,
        'Profit_Margin': np.round(profit_margin, 3),
        'Category': np.random.choice(categories, len(dates)),
        'Region': np.random.choice(['North', 'South', 'East', 'West'], len(dates))
    })
    
    # Add customer segments
    df['Customer_Segment'] = np.random.choice(
        ['Retail', 'Wholesale', 'Corporate', 'Online'], 
        len(dates),
        p=[0.4, 0.3, 0.2, 0.1]
    )
    
    # Calculate Profit
    df['Profit'] = df['Sales'] * df['Profit_Margin']
    
    return df

# Load data
if uploaded_file is not None:
    df = load_data(uploaded_file)
    st.sidebar.success("✅ Data loaded from uploaded file!")
elif use_sample:
    df = load_data()
    st.sidebar.info("📊 Using sample data for demonstration")
else:
    st.sidebar.warning("⚠️ Please upload a CSV file or use sample data")
    df = None

if df is not None:
    # Data preprocessing
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M')
    df['Year'] = df['Date'].dt.year
    df['Quarter'] = df['Date'].dt.quarter
    
    # Sidebar filters
    st.sidebar.subheader("🔍 Filters")
    
    # Date range filter
    min_date = df['Date'].min()
    max_date = df['Date'].max()
    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=[min_date, max_date],
        min_value=min_date,
        max_value=max_date
    )
    
    if len(date_range) == 2:
        start_date, end_date = date_range
        df_filtered = df[(df['Date'] >= pd.to_datetime(start_date)) & 
                         (df['Date'] <= pd.to_datetime(end_date))]
    else:
        df_filtered = df.copy()
    
    # Category filter
    categories = ['All'] + sorted(df['Category'].unique().tolist())
    selected_category = st.sidebar.selectbox("Category", categories)
    
    if selected_category != 'All':
        df_filtered = df_filtered[df_filtered['Category'] == selected_category]
    
    # Region filter
    regions = ['All'] + sorted(df['Region'].unique().tolist())
    selected_region = st.sidebar.selectbox("Region", regions)
    
    if selected_region != 'All':
        df_filtered = df_filtered[df_filtered['Region'] == selected_region]
    
    # Main dashboard content
    st.subheader("📈 Key Performance Indicators")
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    total_sales = df_filtered['Sales'].sum()
    avg_sales = df_filtered['Sales'].mean()
    total_profit = df_filtered['Profit'].sum()
    avg_profit_margin = df_filtered['Profit_Margin'].mean()
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">${total_sales:,.0f}</div>
            <div class="metric-label">Total Sales</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">${avg_sales:,.0f}</div>
            <div class="metric-label">Average Daily Sales</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">${total_profit:,.0f}</div>
            <div class="metric-label">Total Profit</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{avg_profit_margin:.1%}</div>
            <div class="metric-label">Avg Profit Margin</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Charts section
    st.subheader("📊 Sales Analysis")
    
    # Monthly Sales Trend
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Monthly Sales Trend")
        monthly_sales = df_filtered.groupby('Month')['Sales'].sum().reset_index()
        monthly_sales['Month'] = monthly_sales['Month'].astype(str)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(monthly_sales['Month'], monthly_sales['Sales'], 
                marker='o', linewidth=2, color='#1f77b4')
        ax.set_xlabel('Month')
        ax.set_ylabel('Total Sales ($)')
        ax.set_title('Monthly Sales Trend', fontsize=14, fontweight='bold')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        st.pyplot(fig)
    
    with col2:
        st.markdown("#### Monthly Profit Trend")
        monthly_profit = df_filtered.groupby('Month')['Profit'].sum().reset_index()
        monthly_profit['Month'] = monthly_profit['Month'].astype(str)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.bar(monthly_profit['Month'], monthly_profit['Profit'], 
               color='#2ecc71', alpha=0.7)
        ax.set_xlabel('Month')
        ax.set_ylabel('Total Profit ($)')
        ax.set_title('Monthly Profit Trend', fontsize=14, fontweight='bold')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3, axis='y')
        st.pyplot(fig)
    
    # Additional Analysis
    st.subheader("📊 Additional Insights")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Sales by Category")
        category_sales = df_filtered.groupby('Category')['Sales'].sum().sort_values(ascending=True)
        
        fig, ax = plt.subplots(figsize=(8, 6))
        colors = plt.cm.Set3(np.linspace(0, 1, len(category_sales)))
        ax.barh(category_sales.index, category_sales.values, color=colors)
        ax.set_xlabel('Total Sales ($)')
        ax.set_title('Sales by Product Category', fontsize=14, fontweight='bold')
        for i, v in enumerate(category_sales.values):
            ax.text(v, i, f' ${v:,.0f}', va='center')
        st.pyplot(fig)
    
    with col2:
        st.markdown("#### Sales by Region")
        region_sales = df_filtered.groupby('Region')['Sales'].sum().sort_values(ascending=True)
        
        fig, ax = plt.subplots(figsize=(8, 6))
        colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12']
        ax.pie(region_sales.values, labels=region_sales.index, autopct='%1.1f%%',
               colors=colors, startangle=90)
        ax.set_title('Sales Distribution by Region', fontsize=14, fontweight='bold')
        st.pyplot(fig)
    
    # Daily Sales Trend
    st.markdown("#### Daily Sales Trend")
    daily_sales = df_filtered.groupby('Date')['Sales'].sum().reset_index()
    
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.plot(daily_sales['Date'], daily_sales['Sales'], 
            linewidth=1.5, color='#1f77b4', alpha=0.7)
    ax.set_xlabel('Date')
    ax.set_ylabel('Sales ($)')
    ax.set_title('Daily Sales Trend', fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3)
    # Format x-axis to show months
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    plt.xticks(rotation=45)
    st.pyplot(fig)
    
    # Customer Segment Analysis
    st.subheader("👥 Customer Segment Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        segment_sales = df_filtered.groupby('Customer_Segment')['Sales'].sum()
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.bar(segment_sales.index, segment_sales.values, color=['#3498db', '#e74c3c', '#2ecc71', '#f39c12'])
        ax.set_xlabel('Customer Segment')
        ax.set_ylabel('Total Sales ($)')
        ax.set_title('Sales by Customer Segment', fontsize=14, fontweight='bold')
        plt.xticks(rotation=45)
        for i, v in enumerate(segment_sales.values):
            ax.text(i, v, f'${v:,.0f}', ha='center', va='bottom')
        st.pyplot(fig)
    
    with col2:
        segment_profit = df_filtered.groupby('Customer_Segment')['Profit'].sum()
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.pie(segment_profit.values, labels=segment_profit.index, autopct='%1.1f%%',
               colors=['#3498db', '#e74c3c', '#2ecc71', '#f39c12'], startangle=90)
        ax.set_title('Profit by Customer Segment', fontsize=14, fontweight='bold')
        st.pyplot(fig)
    
    # Data Table
    st.subheader("📋 Detailed Data")
    if st.checkbox("Show Raw Data"):
        st.dataframe(df_filtered, use_container_width=True)
        
        # Download button
        csv = df_filtered.to_csv(index=False)
        b64 = base64.b64encode(csv.encode()).decode()
        href = f'<a href="data:file/csv;base64,{b64}" download="sales_data_export.csv">Download CSV Data</a>'
        st.markdown(href, unsafe_allow_html=True)
    
    # Statistical Summary
    st.subheader("📊 Statistical Summary")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Sales Statistics")
        st.dataframe(df_filtered[['Sales']].describe().round(2), use_container_width=True)
    
    with col2:
        st.markdown("#### Profit Statistics")
        st.dataframe(df_filtered[['Profit']].describe().round(2), use_container_width=True)
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style="text-align: center; color: #666; padding: 1rem;">
            <p>Sales Data Dashboard | Built with Python, Streamlit, Pandas, NumPy, Matplotlib</p>
            <p>© 2024 Smriti Nayak</p>
        </div>
        """,
        unsafe_allow_html=True
    )

else:
    st.warning("Please upload a CSV file or enable sample data to get started.")
    
    # Show expected CSV format
    st.subheader("📄 Expected CSV Format")
    st.markdown("""
    Your CSV file should contain the following columns:
    - **Date**: Date of the sale (YYYY-MM-DD format)
    - **Sales**: Sales amount (numeric)
    - **Units_Sold**: Number of units sold (numeric)
    - **Profit_Margin**: Profit margin as decimal (e.g., 0.25 for 25%)
    - **Category**: Product category (text)
    - **Region**: Sales region (text)
    - **Customer_Segment**: Customer segment (text)
    
    You can use the sample data option above to see the dashboard in action!
    """)