import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# Streamlit başlığı
st.set_page_config(page_title="FC Q4 Gösterge Paneli", layout="wide")
st.title("📊 FC Q4 Analiz Dashboard")

# CSV dosyasını yükle (encoding hatasını önlemek için farklı kodlamalar denenir)
file_path = '/mnt/data/FC_Q4.csv'
try:
    df = pd.read_csv(file_path, encoding='utf-8')
except UnicodeDecodeError:
    try:
        df = pd.read_csv(file_path, encoding='latin1')
    except UnicodeDecodeError:
        df = pd.read_csv(file_path, encoding='windows-1254')

# --- Olasılık Analizi ---
if 'Probability' in df.columns:
    df['Probability'] = df['Probability'].astype(str).str.replace('%', '').astype(float)
    total_100 = df[df['Probability'] == 100].shape[0]
    total_80 = df[df['Probability'] == 80].shape[0]
    total_other = df[~df['Probability'].isin([80, 100])].shape[0]

    olasilik_df = pd.DataFrame({
        'Olasılık': ['%100', '%80', 'Diğer'],
        'Adet': [total_100, total_80, total_other]
    })
    fig_olasilik = px.bar(olasilik_df, x='Olasılık', y='Adet', color='Olasılık', title='Olasılık Dağılımı',
                          color_discrete_sequence=['#4CAF50', '#FFC107', '#9E9E9E'])
else:
    fig_olasilik = go.Figure()

# --- Bölge Dağılımı ---
if 'Region' in df.columns:
    region_counts = df['Region'].value_counts(normalize=True) * 100
    region_df = pd.DataFrame({'Bölge': region_counts.index, 'Oran': region_counts.values})
    fig_bolge = px.pie(region_df, names='Bölge', values='Oran', title='Bölge Dağılımı (%)', color_discrete_sequence=px.colors.qualitative.Set3)
else:
    fig_bolge = go.Figure()

# --- Ürün Dağılımı ---
if 'Product' in df.columns:
    product_counts = df['Product'].value_counts().reset_index()
    product_counts.columns = ['Ürün', 'Adet']
    fig_urun = px.bar(product_counts, x='Ürün', y='Adet', title='3DX ve CATIA V5 Ürün Dağılımı', color='Ürün',
                      color_discrete_sequence=px.colors.qualitative.Vivid)
else:
    fig_urun = go.Figure()

# --- Dashboard Düzeni ---
col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(fig_olasilik, use_container_width=True)
    st.plotly_chart(fig_urun, use_container_width=True)
with col2:
    st.plotly_chart(fig_bolge, use_container_width=True)

st.markdown("---")
st.caption("Bu gösterge paneli, FC Q4 CSV dosyasındaki olasılık, bölge ve ürün dağılımını görselleştirir.")
