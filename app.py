import streamlit as st
from forecast import loaddate,predict_usage,train_forecast_model
import matplotlib.pyplot as plt
import seaborn as sns
import altair as alt
import pandas as pd

from analyzer import detect_anomalies
from recommender import generate_recomendation

st.set_page_config(page_title='Residence Energy Analysis')
st.title("Residence Energy Analysis")
tab1,tab2=st.tabs(["Dashboard","Bot Assistant"])

with tab1:
    st.title("Dashboard of Analysis")
    uploaded_file=st.file_uploader("upload csv file")

    if uploaded_file:
        df=loaddate(uploaded_file)
        if not {'timestamp','usage_kwh'}.issubset(df.columns):
            st.error("csv must contain timestamp, usage_kwh")
            st.stop()

        #chart 1:line chart
        st.subheader('Usage Over Time')
        st.line_chart(df.set_index('timestamp')['usage_kwh'])

        #chart 2:hourly usage baar chart
        st.subheader("Hourly Energy Usage")
        df_groupbyhour=df.groupby('hour')['usage_kwh'].sum().reset_index()
        bar_chart=alt.Chart(df_groupbyhour).mark_bar().encode(x='hour:O',y='usage_kwh:Q',tooltip=['hour','usage_kwh']).properties(height=300)
        st.altair_chart(bar_chart,use_container_width=True)

        #chart 3:heatmap day vs hour
        st.subheader("Heatmap")
        weekday_order=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
        df['day']=pd.Categorical(df['day'],categories=weekday_order,ordered=True)
        headmap_data=df.pivot_table(index='day',columns='hour',values='usage_kwh',aggfunc='sum').fillna(0)
        fig,ax=plt.subplots(figsize=(12,5))
        sns.heatmap(headmap_data,cmap='YlOrRd',annot=True,fmt='.1f',linewidths=0.3,ax=ax)
        st.pyplot(fig)

        #forecasting
        st.subheader("Forecasting Next 24 Hours")
        model=train_forecast_model(df)
        forecast=predict_usage(model,list(range(24)))
        st.line_chart(forecast)

        st.subheader('Anomally Detection')
        anomalies=detect_anomalies(df)
        st.dataframe(anomalies[anomalies['anomaly']==-1])

        st.subheader('Recommendation for Low Usage')
        for rec in generate_recomendation(df):
            st.info(rec)

        st.caption('@ copyrights by rani 2025')

with tab2:
    st.title("Bot Assistant")
    st.subheader('chat bot')
    user_input=st.text_input('Ask Question Regarding Energy Save')
    st.subheader('Answer for the Query')
    st.caption('@ copyrights by rani 2025')
 