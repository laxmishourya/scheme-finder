from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="What documents do I need for the National Scholarship for Postgraduate Studies?",
    config=types.GenerateContentConfig(
        system_instruction="You answer in one short sentence.",
        max_output_tokens=1000,
    ),
)

print(response.text)
print(response.usage_metadata)

for m in client.models.list():
    print(m.name)