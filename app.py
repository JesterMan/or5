import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Oregon District 05 Federal Spending", layout="wide")

df = pd.read_csv('OR05FedFun.csv')

st.title("Federal Contract Spending - Oregon Congressional District 05")

city_totals = df.groupby('prime_award_primary_place_of_performance_city_name')['prime_award_total_outlayed_amount'].sum().reset_index()
city_totals = city_totals.sort_values('prime_award_total_outlayed_amount', ascending=False)

fig = px.bar(city_totals, 
    x='prime_award_primary_place_of_performance_city_name',
    y='prime_award_total_outlayed_amount',
    title='Total Spending by City'
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("All Contract Details")
st.dataframe(df)
