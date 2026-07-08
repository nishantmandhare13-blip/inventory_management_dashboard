
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Inventory Management Dashboard",layout="wide")

st.markdown("""
<style>
.stApp {background:#0E1117;color:white;}
[data-testid="stSidebar"]{background:#161B22;}
</style>
""",unsafe_allow_html=True)

st.title("📦 Inventory Management Dashboard")

uploaded=st.file_uploader("Upload Inventory CSV",type="csv")
if uploaded:
    df=pd.read_csv(uploaded)
else:
    df=pd.read_csv("inventory.csv")

required=["Product","Category","Supplier","Stock","Reorder_Level","Unit_Price"]
missing=[c for c in required if c not in df.columns]
if missing:
    st.error(f"Missing columns: {missing}")
    st.stop()

df["Inventory_Value"]=df["Stock"]*df["Unit_Price"]

c1,c2,c3,c4=st.columns(4)
c1.metric("Products",len(df))
c2.metric("Inventory Value",f"${df['Inventory_Value'].sum():,.0f}")
low=df[df.Stock<=df.Reorder_Level]
c3.metric("Low Stock",len(low))
c4.metric("Suppliers",df.Supplier.nunique())

st.subheader("Low Stock Alerts")
st.dataframe(low,use_container_width=True)

col1,col2=st.columns(2)
with col1:
    fig=px.pie(df,names="Category",values="Inventory_Value",title="Inventory Value by Category",hole=.5)
    st.plotly_chart(fig,use_container_width=True)
with col2:
    fig=px.bar(df.groupby("Supplier",as_index=False)["Inventory_Value"].sum(),
               x="Supplier",y="Inventory_Value",title="Supplier Analysis")
    st.plotly_chart(fig,use_container_width=True)

st.subheader("Inventory Table")
st.dataframe(df,use_container_width=True)
