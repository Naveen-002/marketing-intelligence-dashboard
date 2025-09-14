import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta

# Basic page setup
st.set_page_config(
    page_title="Marketing Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional CSS styling
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global styling */
    .main .block-container {
        padding-top: 0.5rem;
        padding-bottom: 1rem;
        max-width: 1200px;
    }
    
    /* Professional header styling */
    .main-header {
        font-family: 'Inter', sans-serif;
        font-size: 2.5rem;
        font-weight: 700;
        color: #1a1a1a;
        text-align: center;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
    }
    
    .sub-header {
        font-family: 'Inter', sans-serif;
        font-size: 1.1rem;
        font-weight: 400;
        color: #6b7280;
        text-align: center;
        margin-bottom: 0.25rem;
    }
    
    .assessment-tag {
        font-family: 'Inter', sans-serif;
        font-size: 0.9rem;
        font-weight: 500;
        color: #9ca3af;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    /* Professional metric cards */
    .metric-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
        transition: all 0.2s ease;
    }
    
    .metric-card:hover {
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        transform: translateY(-1px);
    }
    
    /* Enhanced tab styling */
    .stTabs [data-baseweb="tab-list"] {
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
        border-radius: 12px 12px 0 0;
        border: 1px solid #e5e7eb;
        border-bottom: none;
        padding: 0.5rem 1rem 0 1rem;
        font-family: 'Inter', sans-serif;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
    }
    
    .stTabs [data-baseweb="tab"] {
        font-family: 'Inter', sans-serif;
        font-weight: 500;
        font-size: 0.95rem;
        color: #64748b;
        margin-right: 0.5rem;
        padding: 0.75rem 1.25rem;
        border-radius: 8px 8px 0 0;
        transition: all 0.2s ease;
        border: 1px solid transparent;
        border-bottom: none;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #ffffff 0%, #f1f5f9 100%);
        color: #1e293b;
        font-weight: 600;
        border: 1px solid #e5e7eb;
        border-bottom: 1px solid #ffffff;
        box-shadow: 0 -2px 8px rgba(0, 0, 0, 0.05);
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(255, 255, 255, 0.7);
        color: #475569;
    }
    
    /* Tab content styling */
    .stTabs [data-baseweb="tab-panel"] {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-top: none;
        border-radius: 0 0 12px 12px;
        padding: 1.5rem;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
    }
    
    /* Professional headers */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        color: #1e293b;
        margin-bottom: 1rem;
    }
    
    h2 {
        font-size: 1.5rem;
        margin-bottom: 1.5rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #e5e7eb;
    }
    
    /* Enhanced dataframe styling */
    .stDataFrame {
        font-family: 'Inter', sans-serif !important;
        font-size: 14px !important;
        border-radius: 8px !important;
        overflow: hidden !important;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1) !important;
    }
    
    .stDataFrame table {
        font-size: 14px !important;
        border-collapse: separate !important;
        border-spacing: 0 !important;
    }
    
    .stDataFrame th {
        font-size: 13px !important;
        font-weight: 600 !important;
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%) !important;
        color: #374151 !important;
        padding: 12px 16px !important;
        border-bottom: 2px solid #e5e7eb !important;
        text-transform: uppercase !important;
        letter-spacing: 0.05em !important;
    }
    
    .stDataFrame td {
        font-size: 14px !important;
        padding: 12px 16px !important;
        border-bottom: 1px solid #f3f4f6 !important;
        color: #374151 !important;
    }
    
    .stDataFrame tr:hover {
        background-color: #f8fafc !important;
    }
    
    /* Performance indicators styling */
    .stDataFrame td:has-text("🟢") {
        background: linear-gradient(135deg, #d1fae5 0%, #a7f3d0 100%) !important;
        color: #065f46 !important;
        font-weight: 600 !important;
        border-left: 4px solid #10b981 !important;
    }
    
    .stDataFrame td:has-text("🟡") {
        background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%) !important;
        color: #92400e !important;
        font-weight: 600 !important;
        border-left: 4px solid #f59e0b !important;
    }
    
    .stDataFrame td:has-text("🟠") {
        background: linear-gradient(135deg, #fed7aa 0%, #fdba74 100%) !important;
        color: #c2410c !important;
        font-weight: 600 !important;
        border-left: 4px solid #f97316 !important;
    }
    
    .stDataFrame td:has-text("🔴") {
        background: linear-gradient(135deg, #fecaca 0%, #fca5a5 100%) !important;
        color: #991b1b !important;
        font-weight: 700 !important;
        border-left: 4px solid #ef4444 !important;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        border-right: 1px solid #e5e7eb;
        padding-top: 0 !important;
        margin-top: 0 !important;
        position: relative !important;
        top: 0 !important;
    }
    
    /* Reduce top spacing in sidebar */
    .css-1d391kg > div:first-child {
        margin-top: 0 !important;
        padding-top: 0 !important;
        position: relative !important;
        top: 0 !important;
    }
    
    /* Force sidebar to start at very top */
    .css-1d391kg .stMarkdown:first-child {
        margin-top: 0 !important;
        padding-top: 0 !important;
        position: relative !important;
        top: 0 !important;
    }
    
    /* Remove all top spacing from sidebar elements */
    .css-1d391kg .stMarkdown {
        margin-top: 0 !important;
        padding-top: 0 !important;
    }
    
    /* Ultra-aggressive top positioning */
    .css-1d391kg .stMarkdown:first-child div {
        margin-top: 0 !important;
        padding-top: 0 !important;
        position: relative !important;
        top: 0 !important;
    }
    
    /* Force the very first element to top */
    .css-1d391kg > div:first-child > div:first-child {
        margin-top: 0 !important;
        padding-top: 0 !important;
        position: relative !important;
        top: 0 !important;
    }
    
    /* Button styling */
    .stButton > button {
        font-family: 'Inter', sans-serif;
        font-weight: 500;
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        transition: all 0.2s ease;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #1d4ed8 0%, #1e40af 100%);
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
    }
    
    /* Metric styling */
    .metric-container {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        border: 1px solid #e5e7eb;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
        width: 100%;
        max-width: 100%;
        overflow: hidden;
    }
    
    /* Ensure metric values fit within containers */
    .metric-container div {
        max-width: 100%;
        overflow: hidden;
    }
    
    /* Chart containers */
    .plotly-chart {
        border-radius: 8px;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    }
    
    /* Info boxes */
    .stAlert {
        border-radius: 8px;
        border: 1px solid #e5e7eb;
    }
    
    /* Aggressive spacing removal */
    .main .block-container {
        padding-top: 0 !important;
        margin-top: 0 !important;
    }
    
    /* Override Streamlit's default spacing */
    .stApp > div:first-child {
        padding-top: 0 !important;
        margin-top: 0 !important;
    }
    
    /* Remove space above first element */
    .main .block-container > div:first-child {
        margin-top: 0 !important;
        padding-top: 0 !important;
    }
    
    /* Force remove all top spacing */
    .stApp {
        padding-top: 0 !important;
    }
    
    .stApp > div {
        padding-top: 0 !important;
    }
    
    /* Override Streamlit's main container */
    .main .block-container {
        padding-top: 0 !important;
        margin-top: 0 !important;
    }
    
    /* Remove space from the very first element */
    .main .block-container > div:first-child {
        margin-top: 0 !important;
        padding-top: 0 !important;
    }
    
    /* Override any remaining spacing */
    .stApp > div:first-child > div:first-child {
        padding-top: 0 !important;
        margin-top: 0 !important;
    }
    
    /* Reduce spacing between elements */
    .main .block-container > div {
        margin-top: 0.5rem !important;
    }
    
    /* Compact header spacing */
    .main .block-container > div:first-child {
        margin-top: 0 !important;
        margin-bottom: 0.5rem !important;
    }
    
    /* Reduce KPI section spacing */
    h3 {
        margin-top: 0.5rem !important;
        margin-bottom: 0.75rem !important;
    }
    
    /* Reduce sidebar spacing */
    .css-1d391kg .stMarkdown {
        margin-bottom: 0.125rem !important;
    }
    
    .css-1d391kg .stSelectbox,
    .css-1d391kg .stMultiSelect,
    .css-1d391kg .stDateInput {
        margin-bottom: 0.25rem !important;
    }
    
    /* Reduce spacing between sidebar elements */
    .css-1d391kg > div {
        margin-bottom: 0.125rem !important;
    }
    
    /* Remove all spacing between filter sections */
    .css-1d391kg .stMarkdown + .stMultiSelect {
        margin-top: 0 !important;
    }
    
    .css-1d391kg .stMultiSelect + .stMarkdown {
        margin-top: 0 !important;
    }
    
    /* Compact sidebar dividers */
    .css-1d391kg hr {
        margin: 0 !important;
        display: none !important;
    }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f5f9;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #cbd5e1;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #94a3b8;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    # Load the CSV files
    facebook = pd.read_csv('Facebook.csv')
    google = pd.read_csv('Google.csv')
    tiktok = pd.read_csv('TikTok.csv')
    business = pd.read_csv('business.csv')
    
    # Fix dates
    facebook['date'] = pd.to_datetime(facebook['date'])
    google['date'] = pd.to_datetime(google['date'])
    tiktok['date'] = pd.to_datetime(tiktok['date'])
    business['date'] = pd.to_datetime(business['date'])
    
    # Add platform names
    facebook['platform'] = 'Facebook'
    google['platform'] = 'Google'
    tiktok['platform'] = 'TikTok'
    
    # Combine all marketing data
    marketing_data = pd.concat([facebook, google, tiktok], ignore_index=True)
    
    # Calculate marketing metrics
    marketing_data['ctr'] = (marketing_data['clicks'] / marketing_data['impression'] * 100).round(2)
    marketing_data['cpc'] = (marketing_data['spend'] / marketing_data['clicks']).round(2)
    marketing_data['roas'] = (marketing_data['attributed revenue'] / marketing_data['spend']).round(2)
    marketing_data['conversion_rate'] = (marketing_data['clicks'] / marketing_data['impression'] * 100).round(2)  # Simplified
    marketing_data['cac'] = (marketing_data['spend'] / (marketing_data['attributed revenue'] / 50)).round(2)  # Assuming $50 AOV
    
    # Business metrics
    business['aov'] = (business['total revenue'] / business['# of orders']).round(2)
    business['conversion_rate'] = (business['# of orders'] / business['# of orders'] * 100).round(2)  # Simplified
    business['cac'] = (business['total revenue'] / business['new customers']).round(2)
    
    return marketing_data, business

def get_kpis(marketing_data, business_data, date_range=None):
    if date_range:
        marketing_filtered = marketing_data[marketing_data['date'].between(date_range[0], date_range[1])]
        business_filtered = business_data[business_data['date'].between(date_range[0], date_range[1])]
    else:
        marketing_filtered = marketing_data
        business_filtered = business_data
    
    # Get totals
    total_spend = marketing_filtered['spend'].sum()
    total_revenue = marketing_filtered['attributed revenue'].sum()
    total_orders = business_filtered['# of orders'].sum()
    new_customers = business_filtered['new customers'].sum()
    avg_roas = marketing_filtered['roas'].mean()
    avg_aov = business_filtered['aov'].mean()
    
    return {
        'total_spend': total_spend,
        'total_revenue': total_revenue,
        'total_orders': total_orders,
        'new_customers': new_customers,
        'avg_roas': avg_roas,
        'avg_aov': avg_aov
    }

def main():
    # Ultra-compact professional header
    st.markdown("""
    <div style="text-align: center; padding: 0.25rem 0; margin-bottom: 0.25rem; background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); border-radius: 6px; border: 1px solid #e5e7eb; box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);">
        <h1 style="font-family: 'Inter', sans-serif; font-size: 1.25rem; font-weight: 700; color: #1a1a1a; margin: 0 0 0.0625rem 0; letter-spacing: -0.02em;">Marketing Intelligence Dashboard</h1>
        <p style="font-family: 'Inter', sans-serif; font-size: 0.75rem; font-weight: 400; color: #6b7280; margin: 0;">E-commerce Marketing Performance Analysis</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Load data
    marketing_data, business_data = load_data()
    
    # Professional sidebar with enhanced styling
    st.sidebar.markdown("""
    <div style="padding: 0; border-bottom: 2px solid #e5e7eb; margin-bottom: 0.25rem; margin-top: 0; position: relative; top: 0;">
        <h3 style="color: #1e293b; margin: 0; padding: 0.25rem 0; font-family: 'Inter', sans-serif; font-weight: 600; font-size: 0.85rem;">🔍 Filters & Controls</h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Date filter
    min_date = marketing_data['date'].min().date()
    max_date = marketing_data['date'].max().date()
    
    st.sidebar.markdown("**📅 Date Range**")
    date_range = st.sidebar.date_input(
        "Select date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
        label_visibility="collapsed"
    )
    
    # Platform filter
    st.sidebar.markdown("**🌐 Platforms**")
    platforms = st.sidebar.multiselect(
        "Select platforms",
        options=marketing_data['platform'].unique(),
        default=marketing_data['platform'].unique(),
        label_visibility="collapsed"
    )
    
    # State filter
    st.sidebar.markdown("**🗺️ States**")
    states = st.sidebar.multiselect(
        "Select states",
        options=marketing_data['state'].unique(),
        default=marketing_data['state'].unique(),
        label_visibility="collapsed"
    )
    
    # Tactic filter
    st.sidebar.markdown("**🎯 Tactics**")
    tactics = st.sidebar.multiselect(
        "Select tactics",
        options=marketing_data['tactic'].unique(),
        default=marketing_data['tactic'].unique(),
        label_visibility="collapsed"
    )
    
    # Info box with professional styling
    st.sidebar.markdown("""
    <div style="background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%); padding: 1rem; border-radius: 8px; border-left: 4px solid #3b82f6; margin: 1rem 0;">
        <p style="margin: 0; font-size: 0.875rem; color: #1e40af; font-weight: 500;">
            ℹ️ <strong>Note:</strong> Orders and customers are company-wide totals, not filtered by state.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Data export section
    st.sidebar.markdown("""
    <div style="padding: 1rem 0; border-top: 2px solid #e5e7eb; margin-top: 1.5rem;">
        <h3 style="color: #1e293b; margin: 0 0 1rem 0; font-family: 'Inter', sans-serif; font-weight: 600;">📊 Export Data</h3>
    </div>
    """, unsafe_allow_html=True)
    
    # Apply filters
    marketing_filtered = marketing_data[
        (marketing_data['platform'].isin(platforms)) &
        (marketing_data['state'].isin(states)) &
        (marketing_data['tactic'].isin(tactics))
    ]
    
    if len(date_range) == 2:
        marketing_filtered = marketing_filtered[
            (marketing_filtered['date'].dt.date >= date_range[0]) &
            (marketing_filtered['date'].dt.date <= date_range[1])
        ]
        
        business_filtered = business_data[
            (business_data['date'].dt.date >= date_range[0]) &
            (business_data['date'].dt.date <= date_range[1])
        ]
    else:
        business_filtered = business_data
    
    # Data export (after filters applied)
    if st.sidebar.button("Download Filtered Data"):
        csv = marketing_filtered.to_csv(index=False)
        st.sidebar.download_button(
            label="Download CSV",
            data=csv,
            file_name="marketing_data_filtered.csv",
            mime="text/csv"
        )
    
    # KPI Metrics with professional styling
    st.markdown("### 📊 Key Performance Indicators")
    
    kpis = get_kpis(marketing_filtered, business_filtered)
    
    # Calculate ROAS for visual indicators
    overall_roas = kpis['total_revenue'] / kpis['total_spend'] if kpis['total_spend'] > 0 else 0
    
    # Create professional metric cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-container">
            <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
                <span style="font-size: 1.5rem; margin-right: 0.5rem;">💰</span>
                <span style="font-weight: 600; color: #374151;">Marketing Spend</span>
            </div>
            <div style="font-size: 1.25rem; font-weight: 700; color: #1f2937; margin-bottom: 0.25rem; word-wrap: break-word; overflow-wrap: break-word; line-height: 1.2;">
                ${:,}
            </div>
            <div style="font-size: 0.875rem; color: #6b7280;">
                Filtered by platform/state/tactic
            </div>
        </div>
        """.format(kpis['total_spend']), unsafe_allow_html=True)
    
    with col2:
        roas_indicator = "🟢" if overall_roas > 2.0 else "🟡" if overall_roas > 1.5 else "🔴"
        st.markdown("""
        <div class="metric-container">
            <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
                <span style="font-size: 1.5rem; margin-right: 0.5rem;">📈</span>
                <span style="font-weight: 600; color: #374151;">Attributed Revenue</span>
            </div>
            <div style="font-size: 1.25rem; font-weight: 700; color: #1f2937; margin-bottom: 0.25rem; word-wrap: break-word; overflow-wrap: break-word; line-height: 1.2;">
                ${:,}
            </div>
            <div style="font-size: 0.875rem; color: #6b7280;">
                {:.1f}x ROAS {} • Filtered by platform/state/tactic
            </div>
        </div>
        """.format(kpis['total_revenue'], overall_roas, roas_indicator), unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-container">
            <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
                <span style="font-size: 1.5rem; margin-right: 0.5rem;">📦</span>
                <span style="font-weight: 600; color: #374151;">Total Orders</span>
            </div>
            <div style="font-size: 1.25rem; font-weight: 700; color: #1f2937; margin-bottom: 0.25rem; word-wrap: break-word; overflow-wrap: break-word; line-height: 1.2;">
                {:,}
            </div>
            <div style="font-size: 0.875rem; color: #6b7280;">
                Company-wide (not filtered)
            </div>
        </div>
        """.format(kpis['total_orders']), unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-container">
            <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
                <span style="font-size: 1.5rem; margin-right: 0.5rem;">👥</span>
                <span style="font-weight: 600; color: #374151;">New Customers</span>
            </div>
            <div style="font-size: 1.25rem; font-weight: 700; color: #1f2937; margin-bottom: 0.25rem; word-wrap: break-word; overflow-wrap: break-word; line-height: 1.2;">
                {:,}
            </div>
            <div style="font-size: 0.875rem; color: #6b7280;">
                Company-wide (not filtered)
            </div>
        </div>
        """.format(kpis['new_customers']), unsafe_allow_html=True)
    
    # Tabs
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["Overview", "Platforms", "Tactics", "Geography", "Attribution", "Insights"])
    
    with tab1:
        # Place header and chart directly, no container or columns
        st.markdown("<h2>Overview</h2>", unsafe_allow_html=True)
        if len(marketing_filtered) > 0:
            # Daily spend and revenue chart directly after header
            daily_data = marketing_filtered.groupby('date').agg({
                'spend': 'sum',
                'attributed revenue': 'sum'
            }).reset_index()
            fig = make_subplots(specs=[[{"secondary_y": True}]])
            fig.add_trace(
                go.Scatter(x=daily_data['date'], y=daily_data['spend'], 
                          name="Spend", line=dict(color='#e74c3c', width=3)),
                secondary_y=False,
            )
            fig.add_trace(
                go.Scatter(x=daily_data['date'], y=daily_data['attributed revenue'], 
                          name="Revenue", line=dict(color='#27ae60', width=3)),
                secondary_y=True,
            )
            fig.update_layout(
                title="Spend vs Revenue Over Time",
                height=400,
                title_font_size=18,
                title_font_color="#1e293b",
                font_family="Inter",
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                xaxis=dict(
                    gridcolor="#f1f5f9",
                    linecolor="#e5e7eb",
                    title_font_size=14,
                    tickfont_size=12
                ),
                yaxis=dict(
                    gridcolor="#f1f5f9",
                    linecolor="#e5e7eb",
                    title_font_size=14,
                    tickfont_size=12
                ),
                yaxis2=dict(
                    gridcolor="#f1f5f9",
                    linecolor="#e5e7eb",
                    title_font_size=14,
                    tickfont_size=12
                ),
                legend=dict(
                    font_size=12,
                    bgcolor="rgba(255,255,255,0.8)",
                    bordercolor="#e5e7eb",
                    borderwidth=1
                )
            )
            st.plotly_chart(fig, width='stretch')
            
            # Create side-by-side layout for ROAS chart and Campaign table
            col1, col2 = st.columns(2)
            
            with col1:
                # ROAS by platform
                platform_roas = marketing_filtered.groupby('platform')['roas'].mean().reset_index()
                
                if len(platform_roas) > 0:
                    # Create unique gradient colors for each platform
                    platform_roas = platform_roas.sort_values('roas', ascending=False).reset_index(drop=True)
                    n_platforms = len(platform_roas)
                    
                    # Generate unique gradient colors with proper bounds checking
                    colors = []
                    for i in range(n_platforms):
                        ratio = i / (n_platforms - 1) if n_platforms > 1 else 0
                        
                        # Create smooth gradient from green to red with bounds checking
                        if ratio <= 0.33:  # Top third - Green to Yellow
                            r = max(0, min(255, int(255 * (1 - ratio * 3))))
                            g = 255
                            b = max(0, min(255, int(255 * ratio * 3)))
                        elif ratio <= 0.66:  # Middle third - Yellow to Orange
                            r = 255
                            g = max(0, min(255, int(255 * (1 - (ratio - 0.33) * 3))))
                            b = 0
                        else:  # Bottom third - Orange to Red
                            r = 255
                            g = max(0, min(255, int(255 * (1 - (ratio - 0.66) * 3))))
                            b = 0
                        
                        colors.append(f'rgb({r}, {g}, {b})')
                    
                    fig = px.bar(platform_roas, x='platform', y='roas', 
                                title="ROAS by Platform",
                                color='roas',
                                color_continuous_scale='RdYlGn_r')
                    fig.update_traces(
                        marker_line=dict(width=2, color='rgba(0,0,0,0.1)'),
                        marker=dict(
                            line=dict(width=2, color='rgba(255,255,255,0.8)'),
                            cornerradius=4
                        )
                    )
                    fig.update_layout(
                        height=400,
                        title_font_size=18,
                        title_font_color="#1e293b",
                        font_family="Inter",
                        plot_bgcolor="rgba(0,0,0,0)",
                        paper_bgcolor="rgba(0,0,0,0)",
                        xaxis=dict(
                            title="Platform",
                            title_font_size=14,
                            tickfont_size=12,
                            gridcolor="#f1f5f9",
                            linecolor="#e5e7eb"
                        ),
                        yaxis=dict(
                            title="ROAS",
                            title_font_size=14,
                            tickfont_size=12,
                            gridcolor="#f1f5f9",
                            linecolor="#e5e7eb"
                        ),
                        showlegend=False
                    )
                    st.plotly_chart(fig, width='stretch')
                else:
                    st.write("No platform data available")
            
            with col2:
                # Campaign table with conditional formatting
                st.subheader("Campaign Performance")
                campaign_data = marketing_filtered.groupby(['platform', 'campaign']).agg({
                    'spend': 'sum',
                    'attributed revenue': 'sum',
                    'roas': 'mean'
                }).round(2).reset_index()  # Keep platform and campaign columns
                
                if len(campaign_data) > 0:
                    campaign_data = campaign_data.sort_values('roas', ascending=False).reset_index(drop=True)
                    n_campaigns = len(campaign_data)
                    
                    # Add performance indicators with simple text and emojis
                    def get_performance_indicator(index, total, roas):
                        # Create simple performance indicators
                        ratio = index / (total - 1) if total > 1 else 0
                        
                        if ratio <= 0.2:  # Top 20%
                            return "🟢 Excellent"
                        elif ratio <= 0.4:  # Next 20%
                            return "🟡 Good"
                        elif ratio <= 0.6:  # Next 20%
                            return "🟠 Fair"
                        elif ratio <= 0.8:  # Next 20%
                            return "🔴 Poor"
                        else:  # Bottom 20%
                            return "🔴 Critical"
                    
                    campaign_data['Performance'] = [
                        get_performance_indicator(i, n_campaigns, roas)
                        for i, roas in enumerate(campaign_data['roas'])
                    ]
                    
                    # Add simple ROAS values with performance-based formatting
                    campaign_data['ROAS_Display'] = [
                        f"{x:.2f}x" for x in campaign_data['roas']
                    ]
                    
                    # Add growth indicators (simplified - comparing to mean)
                    mean_roas = campaign_data['roas'].mean()
                    campaign_data['Trend'] = campaign_data['roas'].apply(
                        lambda x: '📈 Above Avg' if x > mean_roas else '📉 Below Avg'
                    )
                    
                    # Display with enhanced styling and cleaner formatting
                    # Rename columns for professional appearance
                    display_data = campaign_data[['platform', 'campaign', 'spend', 'attributed revenue', 'roas', 'Performance', 'Trend']].copy()
                    display_data.columns = ['Platform', 'Campaign', 'Spend ($)', 'Attributed Revenue ($)', 'ROAS', 'Performance', 'Trend']
                    
                    st.dataframe(
                        display_data,
                        width='stretch',
                        height=400,
                        hide_index=True  # This ensures no index column is shown
                    )
                else:
                    st.write("No campaign data available")
        else:
            st.write("No data available for selected filters")
    
    with tab2:
        st.header("Platforms")
        
        if len(marketing_filtered) > 0:
            col1, col2 = st.columns(2)
            
            with col1:
                # Platform spend
                platform_spend = marketing_filtered.groupby('platform')['spend'].sum().reset_index()
                
                if len(platform_spend) > 0:
                    fig = px.pie(platform_spend, values='spend', names='platform', 
                                title="Spend by Platform",
                                color_discrete_sequence=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD'])
                    st.plotly_chart(fig, width='stretch')
                else:
                    st.write("No platform data available")
            
            with col2:
                # Platform efficiency
                platform_metrics = marketing_filtered.groupby('platform').agg({
                    'spend': 'sum',
                    'attributed revenue': 'sum',
                    'roas': 'mean'
                }).reset_index()
                
                if len(platform_metrics) > 0:
                    fig = px.scatter(platform_metrics, x='spend', y='attributed revenue',
                                   color='roas', hover_data=['platform'],
                                   title="Spend vs Revenue",
                                   color_continuous_scale='RdYlGn_r')  # Red-Yellow-Green reversed for better visibility
                    fig.update_traces(marker=dict(size=15, line=dict(width=2, color='white')))  # Larger markers with white borders
                    st.plotly_chart(fig, width='stretch')
                else:
                    st.write("No platform data available")
        else:
            st.write("No data available for selected filters")
    
    with tab3:
        st.header("Tactics")
        
        if len(marketing_filtered) > 0:
            # Tactic performance
            tactic_data = marketing_filtered.groupby('tactic').agg({
                'spend': 'sum',
                'attributed revenue': 'sum',
                'roas': 'mean',
                'ctr': 'mean',
                'cpc': 'mean'
            }).reset_index()
            
            if len(tactic_data) > 0:
                col1, col2 = st.columns(2)
                
                with col1:
                    fig = px.bar(tactic_data, x='tactic', y='roas', 
                                title="ROAS by Tactic",
                                color='roas',
                                color_continuous_scale='Bluered')  # Light blue to dark red gradient
                    st.plotly_chart(fig, width='stretch')
                
                with col2:
                    fig = px.scatter(tactic_data, x='spend', y='attributed revenue', 
                                   color='roas', hover_data=['tactic', 'ctr'],
                                   title="Spend vs Revenue by Tactic",
                                   color_continuous_scale='Bluered')  # Light blue to dark red gradient
                    fig.update_traces(marker=dict(size=12))
                    st.plotly_chart(fig, width='stretch')
                
                # Tactic table with visual indicators
                st.subheader("Tactic Performance")
                tactic_data = tactic_data.sort_values('roas', ascending=False)
                
                # Add performance indicators
                tactic_data['Performance'] = tactic_data['roas'].apply(
                    lambda x: '🟢 Excellent' if x > 3.0 else 
                             '🟡 Good' if x > 2.0 else 
                             '🟠 Fair' if x > 1.5 else '🔴 Poor'
                )
                
                # Add efficiency indicators
                tactic_data['Efficiency'] = tactic_data.apply(
                    lambda row: '💰 High Value' if row['roas'] > 2.0 and row['spend'] > tactic_data['spend'].mean() else
                               '📈 High ROI' if row['roas'] > 2.0 else
                               '⚠️ Low ROI' if row['roas'] < 1.5 else '📊 Average',
                    axis=1
                )
                
                # Rename columns for professional appearance
                display_tactic_data = tactic_data[['tactic', 'spend', 'attributed revenue', 'roas', 'Performance', 'Efficiency']].copy()
                display_tactic_data.columns = ['Tactic', 'Spend ($)', 'Attributed Revenue ($)', 'ROAS', 'Performance', 'Efficiency']
                
                st.dataframe(
                    display_tactic_data,
                    width='stretch'
                )
            else:
                st.write("No tactic data available")
        else:
            st.write("No data available for selected filters")
    
    with tab4:
        st.header("Geography")
        
        if len(marketing_filtered) > 0:
            # State performance
            state_data = marketing_filtered.groupby('state').agg({
                'spend': 'sum',
                'attributed revenue': 'sum',
                'roas': 'mean'
            }).reset_index()
            
            if len(state_data) > 0:
                # Add state codes for mapping
                state_mapping = {'NY': 'New York', 'CA': 'California'}
                state_data['state_full'] = state_data['state'].map(state_mapping)
                
                col1, col2 = st.columns(2)
                
                with col1:
                    # Choropleth map for ROAS
                    fig = px.choropleth(
                        state_data,
                        locations='state',
                        color='roas',
                        locationmode='USA-states',
                        scope='usa',
                        title="ROAS by State",
                        color_continuous_scale='RdYlGn',
                        hover_data=['state_full', 'spend', 'attributed revenue']
                    )
                    fig.update_layout(height=400)
                    st.plotly_chart(fig, width='stretch')
                
                with col2:
                    # Bar chart for spend
                    fig = px.bar(state_data, x='state', y='spend', 
                               title="Spend by State",
                               color='roas',
                               color_continuous_scale='RdYlGn')
                    fig.update_layout(height=400)
                    st.plotly_chart(fig, width='stretch')
                
                # State performance table with indicators
                st.subheader("State Performance Summary")
                state_data['Performance'] = state_data['roas'].apply(
                    lambda x: '🟢 High' if x > 2.5 else 
                             '🟡 Medium' if x > 1.8 else '🔴 Low'
                )
                state_data['Spend Level'] = state_data['spend'].apply(
                    lambda x: '💰 High' if x > state_data['spend'].mean() else '💵 Low'
                )
                
                # Rename columns for professional appearance
                display_state_data = state_data[['state', 'state_full', 'spend', 'attributed revenue', 'roas', 'Performance', 'Spend Level']].copy()
                display_state_data.columns = ['State', 'Full State Name', 'Spend ($)', 'Attributed Revenue ($)', 'ROAS', 'Performance', 'Spend Level']
                
                st.dataframe(
                    display_state_data,
                    width='stretch'
                )
            else:
                st.write("No state data available")
        else:
            st.write("No data available for selected filters")
    
    with tab5:
        st.header("Attribution Analysis")
        
        if len(marketing_filtered) > 0 and len(business_filtered) > 0:
            # Attribution vs Total Revenue
            total_attributed = marketing_filtered['attributed revenue'].sum()
            total_business_revenue = business_filtered['total revenue'].sum()
            attribution_rate = (total_attributed / total_business_revenue * 100) if total_business_revenue > 0 else 0
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Attributed Revenue", f"${total_attributed:,.0f}")
            
            with col2:
                st.metric("Total Business Revenue", f"${total_business_revenue:,.0f}")
            
            with col3:
                st.metric("Attribution Rate", f"{attribution_rate:.1f}%")
            
            # Attribution by platform
            platform_attribution = marketing_filtered.groupby('platform').agg({
                'attributed revenue': 'sum',
                'spend': 'sum'
            }).reset_index()
            
            if len(platform_attribution) > 0:
                fig = px.bar(platform_attribution, x='platform', y='attributed revenue', 
                           title="Attributed Revenue by Platform")
                st.plotly_chart(fig, width='stretch')
            
            # Time series comparison
            daily_attributed = marketing_filtered.groupby('date')['attributed revenue'].sum().reset_index()
            daily_total = business_filtered.groupby('date')['total revenue'].sum().reset_index()
            
            fig = make_subplots(specs=[[{"secondary_y": True}]])
            fig.add_trace(
                go.Scatter(x=daily_attributed['date'], y=daily_attributed['attributed revenue'], 
                          name="Attributed Revenue", line=dict(color='blue')),
                secondary_y=False,
            )
            fig.add_trace(
                go.Scatter(x=daily_total['date'], y=daily_total['total revenue'], 
                          name="Total Revenue", line=dict(color='green')),
                secondary_y=True,
            )
            
            fig.update_layout(title="Attributed vs Total Revenue Over Time")
            st.plotly_chart(fig, width='stretch')
        else:
            st.write("No data available for selected filters")
    
    with tab6:
        st.header("Insights & Recommendations")
        
        # Check if we have data
        if len(marketing_filtered) > 0:
            # Get comprehensive insights
            platform_roas = marketing_filtered.groupby('platform')['roas'].mean()
            tactic_roas = marketing_filtered.groupby('tactic')['roas'].mean()
            
            if len(platform_roas) > 0:
                best_platform = platform_roas.idxmax()
                best_roas = platform_roas.max()
                worst_platform = platform_roas.idxmin()
                worst_roas = platform_roas.min()
                
                total_spend = marketing_filtered['spend'].sum()
                total_revenue = marketing_filtered['attributed revenue'].sum()
                overall_roas = total_revenue / total_spend if total_spend > 0 else 0
                
                # Business insights
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Performance Summary")
                    st.write(f"**Best Platform:** {best_platform} ({best_roas:.2f}x ROAS)")
                    st.write(f"**Worst Platform:** {worst_platform} ({worst_roas:.2f}x ROAS)")
                    st.write(f"**Overall ROAS:** {overall_roas:.2f}x")
                    st.write(f"**Total Marketing Spend:** ${total_spend:,.0f}")
                    st.write(f"**Attributed Revenue:** ${total_revenue:,.0f}")
                
                with col2:
                    st.subheader("Tactic Performance")
                    if len(tactic_roas) > 0:
                        best_tactic = tactic_roas.idxmax()
                        best_tactic_roas = tactic_roas.max()
                        st.write(f"**Best Tactic:** {best_tactic} ({best_tactic_roas:.2f}x ROAS)")
                        
                        # Show all tactics
                        for tactic, roas in tactic_roas.items():
                            st.write(f"- {tactic}: {roas:.2f}x ROAS")
                
                # LLM-style narrative insights
                st.subheader("📊 Key Business Insights")
                
                # Generate dynamic insights
                insights = []
                
                # Platform insights
                if len(platform_roas) > 0:
                    best_platform = platform_roas.idxmax()
                    best_roas_val = platform_roas.max()
                    worst_platform = platform_roas.idxmin()
                    worst_roas_val = platform_roas.min()
                    
                    insights.append(f"🎯 **{best_platform}** is the top performer with {best_roas_val:.1f}x ROAS, significantly outperforming {worst_platform} ({worst_roas_val:.1f}x ROAS).")
                
                # Tactic insights
                if len(tactic_roas) > 0:
                    best_tactic = tactic_roas.idxmax()
                    best_tactic_roas = tactic_roas.max()
                    worst_tactic = tactic_roas.idxmin()
                    worst_tactic_roas = tactic_roas.min()
                    
                    insights.append(f"📈 **{best_tactic}** campaigns are driving the highest returns ({best_tactic_roas:.1f}x ROAS), while {worst_tactic} campaigns need optimization ({worst_tactic_roas:.1f}x ROAS).")
                
                # Geographic insights
                state_roas = marketing_filtered.groupby('state')['roas'].mean()
                if len(state_roas) > 0:
                    best_state = state_roas.idxmax()
                    best_state_roas = state_roas.max()
                    worst_state = state_roas.idxmin()
                    worst_state_roas = state_roas.min()
                    
                    insights.append(f"🗺️ **{best_state}** shows strong performance ({best_state_roas:.1f}x ROAS) compared to {worst_state} ({worst_state_roas:.1f}x ROAS), indicating regional opportunity.")
                
                # Spend efficiency insights
                platform_spend = marketing_filtered.groupby('platform')['spend'].sum()
                if len(platform_spend) > 0:
                    highest_spend_platform = platform_spend.idxmax()
                    highest_spend = platform_spend.max()
                    total_spend_all = platform_spend.sum()
                    spend_pct = (highest_spend / total_spend_all * 100)
                    
                    insights.append(f"💰 **{highest_spend_platform}** receives {spend_pct:.0f}% of total marketing spend (${highest_spend:,.0f}), indicating heavy investment in this channel.")
                
                # Attribution insights
                if len(business_filtered) > 0:
                    total_business_revenue = business_filtered['total revenue'].sum()
                    attribution_rate = (total_revenue / total_business_revenue * 100) if total_business_revenue > 0 else 0
                    
                    if attribution_rate > 50:
                        insights.append(f"📊 Marketing attribution is strong at {attribution_rate:.1f}% of total revenue, showing effective campaign tracking and impact.")
                    else:
                        insights.append(f"📊 Marketing attribution is {attribution_rate:.1f}% of total revenue, suggesting potential for improved tracking or attribution modeling.")
                
                # Display insights
                for i, insight in enumerate(insights, 1):
                    st.write(f"{i}. {insight}")
                
                # Concise narrative bullet points
                st.subheader("📋 Executive Summary")
                
                # Generate concise bullet points
                bullets = []
                
                # Platform performance bullets
                if len(platform_roas) > 0:
                    best_platform = platform_roas.idxmax()
                    best_roas_val = platform_roas.max()
                    worst_platform = platform_roas.idxmin()
                    worst_roas_val = platform_roas.min()
                    
                    bullets.append(f"• **{best_platform}** outperformed with ROAS {best_roas_val:.1f}, highest among platforms.")
                    bullets.append(f"• **{worst_platform}** generated lower returns at {worst_roas_val:.1f} ROAS despite similar investment.")
                
                # Tactic performance bullets
                if len(tactic_roas) > 0:
                    best_tactic = tactic_roas.idxmax()
                    best_tactic_roas = tactic_roas.max()
                    worst_tactic = tactic_roas.idxmin()
                    worst_tactic_roas = tactic_roas.min()
                    
                    bullets.append(f"• **{best_tactic}** campaigns delivered highest ROAS {best_tactic_roas:.1f}, outperforming {worst_tactic} ({worst_tactic_roas:.1f}).")
                
                # Geographic performance bullets
                state_roas = marketing_filtered.groupby('state')['roas'].mean()
                if len(state_roas) > 0:
                    best_state = state_roas.idxmax()
                    best_state_roas = state_roas.max()
                    worst_state = state_roas.idxmin()
                    worst_state_roas = state_roas.min()
                    
                    roas_diff = ((best_state_roas - worst_state_roas) / worst_state_roas * 100)
                    bullets.append(f"• **{best_state}** campaigns delivered {roas_diff:.0f}% higher ROAS vs {worst_state} ({best_state_roas:.1f} vs {worst_state_roas:.1f}).")
                
                # Spend efficiency bullets
                platform_spend = marketing_filtered.groupby('platform')['spend'].sum()
                if len(platform_spend) > 0:
                    highest_spend_platform = platform_spend.idxmax()
                    highest_spend = platform_spend.max()
                    total_spend_all = platform_spend.sum()
                    spend_pct = (highest_spend / total_spend_all * 100)
                    
                    bullets.append(f"• **{highest_spend_platform}** receives {spend_pct:.0f}% of marketing spend (${highest_spend:,.0f}), indicating heavy channel investment.")
                
                # Attribution bullets
                if len(business_filtered) > 0:
                    total_business_revenue = business_filtered['total revenue'].sum()
                    attribution_rate = (total_revenue / total_business_revenue * 100) if total_business_revenue > 0 else 0
                    
                    bullets.append(f"• Marketing attribution represents {attribution_rate:.0f}% of total revenue, showing {'strong' if attribution_rate > 50 else 'moderate'} campaign impact.")
                
                # Display bullet points
                for bullet in bullets:
                    st.write(bullet)
                
                # Strategic recommendations
                st.subheader("🎯 Strategic Recommendations")
                
                # Platform recommendations
                if best_roas > 2.0:
                    st.success(f"✅ **Scale {best_platform}:** Excellent performance (ROAS > 2.0x). Consider increasing budget allocation by 20-30%.")
                elif best_roas > 1.5:
                    st.info(f"ℹ️ **Monitor {best_platform}:** Good performance (ROAS > 1.5x). Test scaling with 10-15% budget increase.")
                else:
                    st.warning(f"⚠️ **Optimize All Platforms:** Underperforming campaigns. Review targeting, creative, and bidding strategies.")
                
                # Tactic recommendations
                if len(tactic_roas) > 0:
                    best_tactic = tactic_roas.idxmax()
                    worst_tactic = tactic_roas.idxmin()
                    st.write(f"🎯 **Tactic Strategy:** Double down on {best_tactic} campaigns while A/B testing {worst_tactic} campaigns for improvement.")
                
                # Geographic recommendations
                if len(state_roas) > 0:
                    best_state = state_roas.idxmax()
                    st.write(f"🗺️ **Geographic Expansion:** Consider expanding {best_state} campaign strategies to other markets.")
                
                # Attribution recommendations
                if len(business_filtered) > 0:
                    total_business_revenue = business_filtered['total revenue'].sum()
                    attribution_rate = (total_revenue / total_business_revenue * 100) if total_business_revenue > 0 else 0
                    
                    if attribution_rate < 30:
                        st.warning("⚠️ **Attribution Improvement:** Low attribution rate suggests need for better tracking or multi-touch attribution model.")
                    elif attribution_rate > 70:
                        st.info("ℹ️ **Strong Attribution:** High attribution rate indicates effective marketing measurement.")
            else:
                st.write("No platform data available for selected filters")
        else:
            st.write("No data available for selected filters")

if __name__ == "__main__":
    main()
