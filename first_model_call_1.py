import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
model =os.getenv("OPENAI_MODEL", "gpt-5.6-luna")
if not api_key: 
    print("Key Missing")
else :
    client = OpenAI(api_key=api_key)
    response = client.responses.create(model=model,
    input = "Explain an API using one simple restraunt example")

    print("\n AI response \n")
    print(response.output_text)