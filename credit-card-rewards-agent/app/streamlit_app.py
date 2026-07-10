import requests
import streamlit as st

st.set_page_config(
    page_title="Credit Card Rewards Agent",
    layout="wide"
)

st.title("💳 Credit Card Rewards Agent")

query = st.text_input(
    "Describe your spending",
    placeholder="Example: I am spending ₹50000 on flights"
)

if st.button("Recommend"):

    if not query:

        st.warning(
            "Please enter a query."
        )

    else:

        try:

            response = requests.post(

                "http://127.0.0.1:8000/api/recommend",

                json={
                    "query": query
                }
            )

            data = response.json()

            st.success(
                data["message"]
            )

            st.subheader(
                "🏆 Best Card"
            )

            st.json(
                data["best_card"]
            )

            st.subheader(
                "📌 Alternatives"
            )

            st.json(
                data["alternatives"]
            )

        except Exception as e:

            st.error(
                f"Error: {e}"
            )