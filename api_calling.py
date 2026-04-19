from google import genai
from dotenv import load_dotenv
import os,io

load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key = my_api_key)

def explaination_generator(images):
    prompt = """Give hints of  the code correctly in max 100 words make sure to 
        add necessary markdown to diffenentiate section
    """
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images,prompt]
    )
    return response.text
def solution_generator(images):
    prompt = """Write the correct codeand  Explain everything in 100 words
        and make sure to add necessary markdown to differentiate different section
    """
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents = [images,prompt]
    )
    return response.text