import streamlit as st
from get_skill import main

st.title("LangExtract Demo")

demo_pdf_file_path = "demo.pdf"
pdf_file = st.file_uploader('Upload a PDF file', type=['pdf'])

if pdf_file is not None:
    bytes_data = pdf_file.read()
    
    with open(demo_pdf_file_path,"wb") as f:
        f.write(bytes_data)
    
    if st.button("Process"):

        df = main(demo_pdf_file_path)
        st.dataframe(df, use_container_width=True)