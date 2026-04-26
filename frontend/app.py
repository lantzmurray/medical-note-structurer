"""
Frontend Application for Medical Note Structuring Assistant.

This Streamlit app provides healthcare professionals with a tool to convert
unstructured medical notes into standardized clinical documentation formats.
Users can input individual notes or upload CSV files for batch processing.
"""

import os
import sys

import streamlit as st
import requests

PACKAGE_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..")
)
if PACKAGE_ROOT not in sys.path:
    sys.path.insert(0, PACKAGE_ROOT)

from components import render_app_footer, run_with_status_updates

# Set the main title of the Streamlit app
st.title("Medical Note Structuring Assistant (LLaMA 2)")

# Create a radio button to select input type
# Users choose between single note entry or bulk CSV upload
option = st.radio("Select input type:", ("Single Note", "CSV Upload"))

# Handle single note processing mode
if option == "Single Note":
    # Create a text area for entering unstructured medical notes
    # height=200 provides ample space for detailed clinical notes
    note_text = st.text_area("Enter unstructured medical note:", height=200)

    # Check if the user clicked the "Structure Note" button
    if st.button("Structure Note"):
        # Send the medical note to the backend API for processing
        response = run_with_status_updates(
            lambda: requests.post(
                "http://localhost:8000/structure/",
                data={"text": note_text}
            ),
            start_message="Structuring the medical note..."
        )

        # Check if the request was successful (HTTP 200)
        if response.status_code == 200:
            # Extract the structured note from the JSON response
            structured = response.json().get("structured_note", "Error")

            # Display the structured note section header
            st.subheader("Structured Note:")

            # Render the structured medical note on the page
            st.write(structured)
        else:
            # Display an error message if the backend request failed
            st.error("Error structuring note. Make sure the backend is running.")

# Handle CSV bulk upload mode
else:
    # Create a file uploader for CSV files
    # CSV should contain 'note' or 'text' column with medical notes
    uploaded_file = st.file_uploader("Upload CSV file with 'note' or 'text' column", type=["csv"])

    # Check if a file has been uploaded
    if uploaded_file is not None:
        # Check if the user clicked the "Structure All Notes" button
        if st.button("Structure All Notes"):
            # Prepare the file for upload - get raw bytes
            files = {"file": uploaded_file.getvalue()}

            # Show a keep-alive status while processing occurs
            response = run_with_status_updates(
                lambda: requests.post(
                    "http://localhost:8000/structure_csv/",
                    files=files
                ),
                start_message="Structuring all uploaded notes..."
            )

            # Check if the request was successful (HTTP 200)
            if response.status_code == 200:
                # Extract the list of results from the JSON response
                results = response.json().get("results", [])

                # Display each note with its structured output
                for i, r in enumerate(results, 1):
                    # Show note number as a subheader
                    st.subheader(f"Note {i}:")

                    # Display the original note (truncated to 200 chars for readability)
                    st.write(f"**Original:** {r['original'][:200]}...")

                    # Display the AI-generated structured note
                    st.write(f"**Structured:**\n{r['structured']}")

                    # Add a visual separator between notes
                    st.write("---")
            else:
                # Display an error message if the backend request failed
                st.error("Error processing notes. Make sure the backend is running.")


render_app_footer()
