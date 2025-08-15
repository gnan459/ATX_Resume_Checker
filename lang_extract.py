import os
import textwrap
import langextract as lx
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
os.environ["LANGEXTRACT_API_KEY"] = os.getenv("LANGEXTRACT_API_KEY")

# Few-shot examples for resume extraction
examples = [
        lx.data.ExampleData(
            text=textwrap.dedent("""\
                John Doe is a Machine Learning Engineer with 3 years of experience at Google.
                Skilled in Python, TensorFlow, and NLP."""),
            extractions=[
                lx.data.Extraction(
                    extraction_class="name",
                    extraction_text="John Doe",
                    attributes={"type": "candidate_name"}
                ),
                lx.data.Extraction(
                    extraction_class="job_title",
                    extraction_text="Machine Learning Engineer",
                    attributes={"experience_years": 3}
                ),
                lx.data.Extraction(
                    extraction_class="company",
                    extraction_text="Google"
                ),
                lx.data.Extraction(
                    extraction_class="skill",
                    extraction_text="Python"
                ),
                lx.data.Extraction(
                    extraction_class="skill",
                    extraction_text="TensorFlow"
                ),
                lx.data.Extraction(
                    extraction_class="skill",
                    extraction_text="NLP"
                )
            ]
        )
    ]

# Resume extraction function
def extract_entities(text: str) -> dict:
    result = lx.extract(
        text,
        prompt_description="Extract name, job title, experience, education, and skills from the given resume text.",
        examples=examples,
        model_id="gemini-2.5-pro",
        extraction_passes=3,
        max_workers=10,
        max_char_buffer=1000
    )
    return result

# if __name__ == "__main__":
#     sample_text = """
#     John Doe is a Data Scientist with 5 years of experience in AI and Data Analysis.
#     He holds a Master's degree in Data Science from ABC University.
#     Skilled in SQL, Python, Machine Learning, and Deep Learning.
#     """
#     entities = extract_entities(sample_text)
#     # Access the extractions property of AnnotatedDocument
#     for entity in entities.extractions:
#         print(entity)
