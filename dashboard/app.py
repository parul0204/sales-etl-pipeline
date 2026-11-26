
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import os

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. PROFESSIONAL CSS STYLING
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #f4f7fc;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Dashboard title */
h1 {
    color: #172554;
    font-weight: 800;
    letter-spacing: -1px;
}

/* Section headings */
h2, h3 {
    color: #1e3a8a;
    font-weight: 700;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #eaf0ff;
    border-right: 1px solid #dbeafe;
}

/* Sidebar heading */
section[data-testid="stSidebar"] h2 {
    color: #1e40af;
}

/* KPI cards */
div[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #e2e8f0;
    padding: 22px 18px;
    border-radius: 15px;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
    transition: 0.2s ease-in-out;
}

/* KPI labels */
div[data-testid="stMetricLabel"] {
    color: #64748b;
    font-weight: 600;
}

/* KPI values */
div[data-testid="stMetricValue"] {
    color: #1d4ed8;
    font-weight: 800;
}

/* Chart containers */
div[data-testid="stPlotlyChart"] {
    background-color: white;
    padding: 12px;
    border: 1px solid #e2e8f0;
    border-radius: 15px;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
}

/* Dataframe */
div[data-testid="stDataFrame"] {
    border: 1px solid #e2e8f0;
    border-radius: 12px;
}

/* Download button */
.stDownloadButton button {
    background-color: #1d4ed8;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
    font-weight: 600;
}

/* Divider */
hr {
    border-color: #dbeafe;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. PROJECT PATHS
# ==========================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "sales.db")


# ==========================================
# 4. DASHBOARD HEADER
# ==========================================

st.title("📊 Sales Analytics Dashboard")
st.caption("Business Intelligence | ETL Pipeline for Sales Data Analysis")

st.markdown("---")


# ==========================================
# 5. LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    connection = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM sales",
        connection
    )

    connection.close()

    df["order_date"] = pd.to_datetime(df["order_date"])

    return df


df = load_data()


# ==========================================
# 6. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🎛️ Dashboard Controls")
st.sidebar.markdown("---")

st.sidebar.subheader("Filter Sales Data")

payment_methods = st.sidebar.multiselect(
    "Select Payment Method",
    options=sorted(df["payment_method"].dropna().unique()),
    default=sorted(df["payment_method"].dropna().unique())
)

filtered_df = df[
    df["payment_method"].isin(payment_methods)
]

st.sidebar.markdown("---")

st.sidebar.info(
    "Use the filters to explore sales performance "
    "across different payment methods."
)

st.sidebar.caption("Sales Analytics Dashboard | Python + Streamlit")


# ==========================================
# 7. KPI METRICS
# ==========================================

st.subheader("📈 Business Performance Overview")

total_revenue = filtered_df["total_amount"].sum()
total_orders = len(filtered_df)

average_order = (
    filtered_df["total_amount"].mean()
    if total_orders > 0 else 0
)

total_customers = filtered_df["customer_id"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💰 Total Revenue",
    f"₹{total_revenue:,.2f}"
)

col2.metric(
    "📦 Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "🧾 Average Order Value",
    f"₹{average_order:,.2f}"
)

col4.metric(
    "👥 Unique Customers",
    f"{total_customers:,}"
)

st.markdown("---")


# ==========================================
# 8. MONTHLY REVENUE ANALYSIS
# ==========================================

st.subheader("📅 Monthly Revenue Analysis")

monthly = (
    filtered_df
    .groupby(
        filtered_df["order_date"].dt.to_period("M")
    )["total_amount"]
    .sum()
    .reset_index()
)

monthly["order_date"] = monthly["order_date"].astype(str)

fig1 = px.bar(
    monthly,
    x="order_date",
    y="total_amount",
    title="Monthly Revenue Trend",
    labels={
        "order_date": "Month",
        "total_amount": "Revenue (₹)"
    },
    color_discrete_sequence=["#2563eb"],
    template="plotly_white"
)

fig1.update_layout(
    height=420,
    title_font_size=20,
    title_font_color="#172554",
    xaxis_title="Month",
    yaxis_title="Revenue (₹)",
    showlegend=False,
    margin=dict(l=20, r=20, t=65, b=20),
    plot_bgcolor="white",
    paper_bgcolor="white"
)

fig1.update_traces(
    marker_line_width=0,
    hovertemplate="Month: %{x}<br>Revenue: ₹%{y:,.2f}<extra></extra>"
)

st.plotly_chart(fig1, use_container_width=True)


# ==========================================
# 9. PRODUCT AND PAYMENT ANALYSIS
# ==========================================

col1, col2 = st.columns(2)

# Top products
with col1:

    st.subheader("🏆 Top 10 Products")

    products = (
        filtered_df
        .groupby("product_id")["total_amount"]
        .sum()
        .nlargest(10)
        .reset_index()
    )

    products["product_id"] = products["product_id"].astype(str)

    fig2 = px.bar(
        products,
        x="total_amount",
        y="product_id",
        orientation="h",
        title="Top Products by Revenue",
        labels={
            "product_id": "Product ID",
            "total_amount": "Revenue (₹)"
        },
        color_discrete_sequence=["#0d9488"],
        template="plotly_white"
    )

    fig2.update_layout(
        height=420,
        yaxis=dict(autorange="reversed"),
        showlegend=False,
        title_font_size=18,
        margin=dict(l=20, r=20, t=65, b=20),
        plot_bgcolor="white",
        paper_bgcolor="white"
    )

    fig2.update_traces(
        hovertemplate="Product: %{y}<br>Revenue: ₹%{x:,.2f}<extra></extra>"
    )

    st.plotly_chart(fig2, use_container_width=True)


# Payment distribution
with col2:

    st.subheader("💳 Payment Method Distribution")

    payment = (
        filtered_df["payment_method"]
        .value_counts()
        .reset_index()
    )

    payment.columns = ["payment_method", "orders"]

    fig3 = px.pie(
        payment,
        names="payment_method",
        values="orders",
        title="Orders by Payment Method",
        hole=0.45,
        color_discrete_sequence=[
            "#2563eb",
            "#0d9488",
            "#f59e0b",
            "#8b5cf6"
        ],
        template="plotly_white"
    )

    fig3.update_layout(
        height=420,
        title_font_size=18,
        margin=dict(l=20, r=20, t=65, b=20),
        paper_bgcolor="white",
        legend_title_text="Payment Method"
    )

    fig3.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    st.plotly_chart(fig3, use_container_width=True)


# ==========================================
# 10. SALES TRANSACTION TABLE
# ==========================================

st.markdown("---")

st.subheader("📋 Sales Transaction Details")

st.caption(
    f"Showing {len(filtered_df):,} transactions based on selected filters."
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 11. DOWNLOAD SALES REPORT
# ==========================================

st.markdown("---")

st.subheader("📥 Export Sales Report")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Sales Report (CSV)",
    data=csv_data,
    file_name="sales_analysis_report.csv",
    mime="text/csv"
)


# ==========================================
# 12. FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#64748b; padding:15px;">
        <b>Sales Analytics Dashboard</b><br>
        Built with Python | Pandas | SQLite | Streamlit | Plotly
        <br>
        ETL Pipeline for Sales Data Analysis
    </div>
    """,
    unsafe_allow_html=True
)
