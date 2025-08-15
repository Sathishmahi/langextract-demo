
import os
import pandas as pd
import fitz
import textwrap
import langextract as lx

prompt = textwrap.dedent("""
Extract the employee’s name, relevant skills, GitHub ID (if available), Linkedin ID (if available),total work experience (if available),
and the names of any companies they have previously worked for.
""")

required_keys = ["Skills","github","name","email","work experience","prev or current company"]

def get_text_content(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"file not found {file_path}")
    all_text = []
    doc = fitz.open(file_path)
    for page in doc:
        all_text.append(page.get_text())
    if not all_text:
        return False
    combine_text = "\n\n".join(all_text)
    return combine_text


content = get_text_content("example.pdf")

examples = [
    lx.data.ExampleData(
        text=content,
        extractions=[
            lx.data.Extraction(
                extraction_class="name",
                extraction_text="Sathish Kumar",
            ),
            lx.data.Extraction(
                extraction_class="Skills",
                extraction_text="""
                Python ,Machine Learning ,Deep Leaning, NLP,
                Statistics ,Probability, DeepStream,
                Tensorflow, Langchain ,Numpy, Pandas,
                Matplotlib, DVC (Data Version Control), Git
                MlFlow ,Weights, and biases, MySQL,
                MonogoDB, VectorDB, Docker, Azure
                """,
            ),
            lx.data.Extraction(
                extraction_class="email",
                extraction_text="sathishofficial456@gmail.com",
            ),
            lx.data.Extraction(
                extraction_class="github",
                extraction_text="https://github.com/Sathishmahi",
            ),
            lx.data.Extraction(
                extraction_class="linkedin",
                extraction_text="https://linkedin.com/in/sathish-kumar-AI",
            ),
            lx.data.Extraction(
                extraction_class="work experience",
                extraction_text="AI / ML Engineer",
            ),
            lx.data.Extraction(
                extraction_class="prev or current company",
                extraction_text="Bi3 Technologies",
            ),
        ]
    )
]


def process_text(text):
    result = lx.extract(
    text_or_documents=text,
    prompt_description=prompt,
    examples=examples,
    model_id="gemini-2.5-flash",)

    return result
    
def convert_df(ext_result):
    dic = {}
    for r in ext_result.extractions:
        extraction_class = r.extraction_class
        if extraction_class not in dic:
            dic[extraction_class] = r.extraction_text
        else:
            dic[extraction_class]+=" , "+r.extraction_text
    for k in required_keys:
        if k not in dic:
            dic[k] = "unable to extract"
    return pd.DataFrame(list(dic.items()), columns=["Field", "Content"])


def main(pdf_file_path):
    text_content = get_text_content(pdf_file_path)
    result = process_text(text_content)
    return convert_df(result)