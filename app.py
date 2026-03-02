import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page Configuration
st.set_page_config(page_title="Flight Delay Analysis Dashboard", layout="wide")

st.title("Flight Delay Analysis Dashboard")
st.markdown("### Exploratory Data Analysis of Flight Delays")

# Load Dataset
@st.cache_data
def load_data():
    try:
        data = pd.read_csv("flight_delay_dataset_150_rows.csv")
        return data
    except:
        st.error("Dataset file not found. Please check file name.")
        return None

df = load_data()

if df is not None:

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Basic Statistics")
    st.write(df.describe())

    # Delay by Airline
    if "Airline" in df.columns and "Delay_Minutes" in df.columns:
        st.subheader("Average Delay by Airline")

        airline_delay = df.groupby("Airline")["Delay_Minutes"].mean().reset_index()

        fig1, ax1 = plt.subplots()
        sns.barplot(data=airline_delay, x="Airline", y="Delay_Minutes", ax=ax1)
        plt.xticks(rotation=45)
        st.pyplot(fig1)

    # Delay Distribution
    if "Delay_Minutes" in df.columns:
        st.subheader("Delay Distribution")

        fig2, ax2 = plt.subplots()
        sns.histplot(df["Delay_Minutes"], bins=20, kde=True, ax=ax2)
        st.pyplot(fig2)

    # Delay by Weather
    if "Weather" in df.columns and "Delay_Minutes" in df.columns:
        st.subheader("Average Delay by Weather Condition")

        weather_delay = df.groupby("Weather")["Delay_Minutes"].mean().reset_index()

        fig3, ax3 = plt.subplots()
        sns.barplot(data=weather_delay, x="Weather", y="Delay_Minutes", ax=ax3)
        plt.xticks(rotation=45)
        st.pyplot(fig3)

    # Correlation Heatmap
    st.subheader("Correlation Heatmap")

    numeric_df = df.select_dtypes(include=['number'])

    if not numeric_df.empty:
        fig4, ax4 = plt.subplots()
        sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", ax=ax4)
        st.pyplot(fig4)

else:
    st.stop()