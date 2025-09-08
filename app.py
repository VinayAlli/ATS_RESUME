import streamlit as st
import google.generativeai as genai
import os
import PyPDF2 as pdf
import json

from dotenv import load_dotenv 

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

##Gemini Pro Response

def get_gemini_response(input):
    model=genai.GenerativeModel('gemini-1.5-flash')
    response=model.generate_content(input)
    return response.text

def input_pdf_text(uploaded_file):
    reader = pdf.PdfReader(uploaded_file)   # PdfReader
    text = ""
    for page in reader.pages:               # Directly loop through pages
        text += page.extract_text() or ""   # Handle None safely
    return text


# Prompt Template

input_prompt=""""

Hey Act Like a skilled or very experience ATS (Application Tracking System)

with a deep understanding of tech field, software engineering, data science,data analyst and big data engineer. Your task is to evaluate the resume based on the given job description

You must consider the job market is very competitive and you should provide best assistance for improving thr resumes. Assign the percentage Matching based on Jd and the missing keywords with high accuracy

resume: {text}

description:{jd}

I want the response in one single string having the structure {{"JD Match": "%", "MissingKeywords: []", "Profile Summary":""}}"""

## streamli app
st.title("Smart ATS")
st.text("Improve your Resume ATS")
jd=st.text_area("Paste the Job Description")
uploaded_file=st.file_uploader("Upload your Resume", type='pdf', help="Please upload resume")

submit=st.button("Submit")

if submit:
    if uploaded_file is not None:
        text = input_pdf_text(uploaded_file)
        filled_prompt = input_prompt.format(text=text, jd=jd)  
        response = get_gemini_response(filled_prompt)

        try:
            parsed_response = json.loads(response)
            st.subheader("Results")
            st.json(parsed_response)   # pretty prints JSON in Streamlit
        except:
            st.subheader("Raw Response")
            st.write(response)  # fallback if it's not valid JSON