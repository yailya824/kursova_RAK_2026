
import streamlit as st
import pandas as pd
from analyzer import analyze_logs
from utils import load_logs

st.set_page_config(page_title="Log Anomaly Detector", layout="wide")

st.title("🔐 Виявлення підозрілих патернів у логах доступу")

uploaded_file = st.file_uploader("Завантаж лог-файл (CSV)", type=["csv"])

if uploaded_file:
    df = load_logs(uploaded_file)

    st.subheader("📊 Вхідні дані")
    st.dataframe(df.head(50))

    if st.button("Запустити аналіз"):
        results, anomalies = analyze_logs(df)

        st.subheader("📈 Загальна статистика")
        st.write(results)

        st.subheader("🚨 Підозрілі записи")
        st.dataframe(anomalies)

        st.subheader("📉 Графік активності користувачів")
        st.bar_chart(results.set_index("user")["requests_count"])
