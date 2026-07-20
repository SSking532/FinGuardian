import streamlit as st

def load_css():
    with open("assets/css/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


def sidebar():
    with st.sidebar:

        st.image(
            "assets/logo.png",
            width=120
        )

        st.markdown(
            """
            <div style="text-align:center">
                <h2 style="margin-bottom:0;">FinGuardian</h2>
                <p style="color:#94A3B8;font-size:14px;">
                    AI Powered Fraud Detection
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.divider()