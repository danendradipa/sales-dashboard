import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Penjualan", layout="wide")

st.title("📊 Dashboard Analisis Penjualan")
st.markdown("---")

@st.cache_data
def load_data():
    sales_data = pd.read_csv('data/dataset_penjualan_bersih.csv')
    
    sales_data['date'] = pd.to_datetime(sales_data['date'])
    return sales_data

sales_data = load_data() 


total_keseluruhan_omset = sales_data['total_price'].sum()
total_keseluruhan_kuantitas = sales_data['quantity'].sum()

format_rupiah = f"Rp {total_keseluruhan_omset:,.0f}".replace(',', '.')

col1, col2 = st.columns(2)

with col1:
    st.metric(label="💰 Total Pendapatan Keseluruhan", value=format_rupiah)

with col2:
    st.metric(label="📦 Total Kuantitas Terjual", value=f"{total_keseluruhan_kuantitas} Unit")

st.markdown("---") 

st.subheader("💰 Analisis Pendapatan (Omset)")
col1, col2 = st.columns(2)

with col1:
    top_products_revenue = sales_data.groupby('product_name')['total_price'].sum().sort_values(ascending=False).head(5).reset_index()
    
    fig1 = px.bar(
        top_products_revenue, 
        x='total_price', 
        y='product_name', 
        orientation='h', 
        title='Top 5 Produk (Omset)',
        labels={'total_price': 'Total Pendapatan (Rp)', 'product_name': 'Produk'},
    )

    fig1.update_traces(
        hovertemplate="<b>Produk:</b> %{y}<br><b>Total Pendapatan (Rp):</b> Rp %{x:,.0f}<extra></extra>"
    )

    fig1.update_layout(
        yaxis={'categoryorder':'total ascending'},
        xaxis={
            'tickformat': ',.0f',      
            'tickprefix': 'Rp ',       
            'tickmode': 'linear',      
            'dtick': 20000000          
        }
    ) 
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    top_regions_revenue = sales_data.groupby('region_name')['total_price'].sum().sort_values(ascending=False).reset_index()
    
    fig5 = px.bar(
        top_regions_revenue, 
        x='total_price', 
        y='region_name', 
        orientation='h',
        title='Omset Tertinggi per Wilayah',
        labels={'total_price': 'Total Pendapatan (Rp)', 'region_name': 'Wilayah'},
    )
    fig5.update_traces(
        marker_color='orange',
        hovertemplate="<b>Wilayah:</b> %{y}<br><b>Total Pendapatan (Rp):</b> Rp %{x:,.0f}<extra></extra>"
    )
    fig5.update_layout(
        yaxis={'categoryorder':'total ascending'},
        xaxis={
            'tickformat': ',.0f',
            'tickprefix': 'Rp ',
            'tickmode': 'linear',
            'dtick': 20000000
        })
    st.plotly_chart(fig5, use_container_width=True)

st.markdown("---")

st.subheader("📦 Analisis Permintaan (Kuantitas)")
col3, col4 = st.columns(2)

with col3:
    top_products_qty = sales_data.groupby('product_name')['quantity'].sum().sort_values(ascending=False).reset_index()
    
    fig4 = px.bar(
        top_products_qty, 
        x='product_name', 
        y='quantity', 
        title='Kuantitas Permintaan per Produk',
        labels={'quantity': 'Kuantitas Terjual (Unit)', 'product_name': 'Produk'},
    )
    st.plotly_chart(fig4, use_container_width=True)

with col4:
    top_regions_qty = sales_data.groupby('region_name')['quantity'].sum().sort_values(ascending=False).reset_index()
    
    fig2 = px.bar(
        top_regions_qty, 
        x='region_name', 
        y='quantity', 
        title='Kuantitas Permintaan per Wilayah',
        labels={'quantity': 'Kuantitas Terjual (Unit)', 'region_name': 'Wilayah'},
    )
    fig2.update_traces(marker_color='orange')
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

st.subheader("📈 Tren Penjualan Bulanan")

sales_time_product = (
    sales_data
    .set_index('date')
    .groupby([pd.Grouper(freq='MS'), 'product_name'])
    .agg(total_quantity=('quantity', 'sum'))
    .reset_index()
)

fig3 = px.line(
    sales_time_product, 
    x='date', 
    y='total_quantity', 
    color='product_name',
    markers=True,
    title='Tren Kuantitas Penjualan per Bulan',
    labels={'total_quantity': 'Kuantitas Terjual', 'date': 'Bulan', 'product_name': 'Produk'}
)

fig3.update_xaxes(dtick="M1", tickformat="%b %Y")
st.plotly_chart(fig3, use_container_width=True)
