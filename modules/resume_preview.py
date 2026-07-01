# modules/resume_preview.py

import base64
import streamlit as st


def show_pdf(pdf_path):
    """
    Display PDF inside Streamlit app
    """

    try:
        with open(pdf_path, "rb") as pdf_file:
            base64_pdf = base64.b64encode(
                pdf_file.read()
            ).decode("utf-8")

        pdf_display = f"""
        <iframe
            src="data:application/pdf;base64,{base64_pdf}"
            width="100%"
            height="700"
            type="application/pdf">
        </iframe>
        """

        st.markdown(
            pdf_display,
            unsafe_allow_html=True
        )

    except FileNotFoundError:
        st.error("PDF file not found.")

    except Exception as e:
        st.error(f"Error displaying PDF: {e}")