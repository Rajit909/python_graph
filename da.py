# ==============================================
# Program Name : PDF to Excel Converter
# Author       : ChatGPT
# Description  : Extracts all tables from any PDF
#                and saves them into an Excel file.
# Requirements : pip install pdfplumber pandas openpyxl
# ==============================================

import pandas as pd
import pdfplumber
import os

def pdf_to_excel(pdf_path, output_path="output.xlsx", combine_all=True):
    """
    Extracts tables from a PDF file and saves them into an Excel file.
    
    Parameters:
        pdf_path (str): Path to the input PDF file.
        output_path (str): Path for the output Excel file.
        combine_all (bool): 
            True  -> all tables merged into one sheet
            False -> each table in separate sheet
    """
    if not os.path.exists(pdf_path):
        print("❌ PDF file not found:", pdf_path)
        return
    
    all_tables = []
    print(f"🔍 Reading PDF: {pdf_path}")
    
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            tables = page.extract_tables()
            if not tables:
                continue
            for table in tables:
                df = pd.DataFrame(table)
                # Remove empty rows and columns
                df.dropna(how='all', inplace=True)
                df = df.loc[:, ~df.columns.duplicated()]
                if len(df.columns) > 2 and len(df) > 1:
                    all_tables.append(df)
                    print(f"✅ Table extracted from page {i} ({len(df)} rows)")
    
    if not all_tables:
        print("⚠️ No tables found in the PDF.")
        return
    
    # Save to Excel
    print("💾 Writing tables to Excel...")
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        if combine_all:
            combined_df = pd.concat(all_tables, ignore_index=True)
            combined_df.to_excel(writer, index=False, sheet_name="All_Tables")
        else:
            for idx, df in enumerate(all_tables):
                sheet_name = f"Table_{idx+1}"
                df.to_excel(writer, index=False, sheet_name=sheet_name)
    
    print(f"🎉 Successfully saved: {output_path}")

# -------------------------------
# Example Usage
# -------------------------------
if __name__ == "__main__":
    input_pdf = "cghs.pdf"  # change file name
    output_excel = "CGHS_Rates_Extracted.xlsx"
    
    pdf_to_excel(input_pdf, output_excel, combine_all=True)
