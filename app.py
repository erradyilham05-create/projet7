import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px # مكتبة رائعة للمبيانات التفاعلية

# 1. إعداد الصفحة
st.set_page_config(page_title="Superstore Dashboard", layout="wide")
st.title("📊 Tableau de Bord : Analyse des Ventes")

# 2. الاتصال بالقاعدة (Connexion)
@st.cache_resource # باش ما يبقاش يتصل كل مرة ويثقل التطبيق
def get_engine():
    return create_engine("postgresql://postgres:Ilham*2003@localhost:5432/superstore_db")

engine = get_engine()
df_sales = pd.read_sql("SELECT * FROM global_performance", engine)

# 3. الفلاتر (Filters) في الجنب (Sidebar)
st.sidebar.header("Filtres")
region = st.sidebar.multiselect("Sélectionner la Région:", 
                                options=df_sales["region_name"].unique(),
                                default=df_sales["region_name"].unique())

# تصفية البيانات بناءً على الفلتر
df_filtered = df_sales[df_sales["region_name"].isin(region)]

# 4. حساب المؤشرات الرئيسية (KPIs)
total_sales = df_filtered["total_sales"].sum()
total_profit = df_filtered["total_profit"].sum()
profit_margin = (total_profit / total_sales) * 100 if total_sales != 0 else 0

# عرض الـ KPIs في مربعات جميلة
col1, col2, col3 = st.columns(3)
col1.metric("Ventes Totales", f"{total_sales:,.2f} $")
col2.metric("Profit Total", f"{total_profit:,.2f} $")
col3.metric("Marge Bénéficiaire", f"{profit_margin:.2f} %")

st.markdown("---")

# 5. الرسوم البيانية التفاعلية
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Ventes par Catégorie")
    fig_bar = px.bar(df_filtered, x="category_name", y="total_sales", color="category_name", barmode="group")
    st.plotly_chart(fig_bar, use_container_width=True)

with col_right:
    st.subheader("Répartition du Profit")
    fig_pie = px.pie(df_filtered, values="total_profit", names="category_name", hole=0.4)
    st.plotly_chart(fig_pie, use_container_width=True)