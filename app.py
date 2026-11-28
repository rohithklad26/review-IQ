
import streamlit as st
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Page Configuration
st.set_page_config(
    page_title="ReviewIQ",
    page_icon="⭐",
    layout="wide"
)

# Application Title
st.title("⭐ ReviewIQ")
st.subheader("AI-Powered Customer Review Analyzer")

st.write(
    "Analyze customer product reviews and identify "
    "overall customer sentiment and satisfaction."
)

# Initialize Sentiment Analyzer
analyzer = SentimentIntensityAnalyzer()


# Sentiment Analysis Function
def analyze_review(review):

    score = analyzer.polarity_scores(str(review))["compound"]

    if score >= 0.05:
        return "Positive"

    elif score <= -0.05:
        return "Negative"

    else:
        return "Neutral"


# Main Section
st.header("Customer Review Analysis")

option = st.radio(
    "Choose your input method:",
    ["Enter Review", "Upload CSV"]
)


# Option 1: Enter Review
if option == "Enter Review":

    review = st.text_area(
        "Enter Customer Product Review:"
    )

    if st.button("Analyze Review"):

        if review.strip():

            result = analyze_review(review)

            st.success("Analysis Completed!")

            if result == "Positive":
                st.success("😊 Sentiment: Positive")

            elif result == "Negative":
                st.error("😡 Sentiment: Negative")

            else:
                st.info("😐 Sentiment: Neutral")

        else:
            st.warning("Please enter a customer review.")


# Option 2: Upload CSV
elif option == "Upload CSV":

    file = st.file_uploader(
        "Upload Customer Reviews CSV File",
        type=["csv"]
    )

    if file is not None:

        data = pd.read_csv(file)

        if "review" not in data.columns:

            st.error(
                "CSV file must contain a column named 'review'."
            )

        else:

            data["Sentiment"] = (
                data["review"]
                .fillna("")
                .apply(analyze_review)
            )

            st.success("Reviews Analyzed Successfully!")

            # Display Results
            st.subheader("Analysis Results")
            st.dataframe(data)

            # Overall Sentiment
            st.subheader("Overall Customer Sentiment")

            sentiment_counts = data["Sentiment"].value_counts()

            st.bar_chart(sentiment_counts)

            # Review Statistics
            st.subheader("Customer Satisfaction Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Reviews",
                len(data)
            )

            col2.metric(
                "Positive Reviews",
                (data["Sentiment"] == "Positive").sum()
            )

            col3.metric(
                "Negative Reviews",
                (data["Sentiment"] == "Negative").sum()
            )
