import pandas as pd
import numpy as np
import pdfquery
import streamlit as st
from docx import Document


st.title("SMRB Automation Tool")

def calculate_adjectival_scores(dataframe):
    # Splitting the 'Scores' column into three new columns 'R1', 'R2', 'R3'
    scores_split = dataframe['Scores'].str.split(',', expand=True)
    dataframe['R1'] = scores_split[0].astype(float)
    dataframe['R2'] = scores_split[1].astype(float)
    dataframe['R3'] = scores_split[2].astype(float)

    # Calculate Max and Min
    dataframe['min'] = dataframe[['R1','R2','R3']].min(axis = 1).astype(float)
    dataframe['max'] = dataframe[['R1','R2','R3']].max(axis = 1).astype(float)

    return dataframe

def categorize_adjectival_scores(values):

    if 1.0 <= values <= 1.5:
        return 'EXCELLENT'
    elif 1.6 <= values <= 2.2:
        return 'VERY GOOD'
    elif 2.3 <= values <= 2.8:
        return 'GOOD'
    elif 2.9 <= values <= 3.4:
        return 'FAIR'
    elif 3.5 <= values <= 5.0:
        return 'POOR'


scoring_excel = st.file_uploader("Choose an Excel file", type=["xlsx", "xls"])
pdf_file = st.file_uploader("Choose a PDF file", type=["pdf"])

if scoring_excel is not None:
    try:
        # Read the Excel file into a pandas DataFrame
        df = pd.read_excel(scoring_excel, header = 0)
        df = calculate_adjectival_scores(df)
        df['DescriptorMin'] = df['min'].apply(categorize_adjectival_scores)
        df['DescriptorMax'] = df['max'].apply(categorize_adjectival_scores)

        # Display the DataFrame
        st.write("Data Preview:")
        st.dataframe(df)



    except ValueError as e:
        st.error(f"Error reading Excel file: {e}")
        st.error("Please ensure you have the 'openpyxl' library installed (pip install openpyxl).")

if pdf_file is not None:
    try:
        # Process the PDF file using pdfquery
        pdf = pdfquery.PDFQuery(pdf_file)
        pdf.load()
        st.write("PDF loaded successfully!")
        # You can add more processing logic here as needed

    except Exception as e:
        st.error(f"Error processing PDF file: {e}")