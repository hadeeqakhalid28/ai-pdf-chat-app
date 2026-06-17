import streamlit as st
from groq import Groq
from dotenv import load_dotenv
from PyPDF2 import PdfReader
import os

# Load environment variables
load_dotenv()

# Create Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Streamlit UI
st.title("AI PDF Chat App")

# Upload PDF
uploaded_file = st.file_uploader("Upload a PDF", type="pdf")

if uploaded_file is not None:

    st.success("PDF uploaded successfully!")

    # Read PDF
    pdf_reader = PdfReader(uploaded_file)

    pdf_text = ""

    for page in pdf_reader.pages:
        try:
            text = page.extract_text()

            if text:
                pdf_text += text + "\n"

        except:
            pass

    # Debugging
    st.write("PDF text length:", len(pdf_text))

    # Ask question
    question = st.text_input("Ask a question about the PDF")

    if question:

        try:
            # Send to Groq
            response = client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": f"""
PDF Content:
{pdf_text}

User Question:
{question}
"""
                    }
                ],
                model="llama-3.3-70b-versatile"
            )

            answer = response.choices[0].message.content

            st.subheader("Answer:")
            st.write(answer)

        except Exception as e:
            st.error(f"Error: {e}")