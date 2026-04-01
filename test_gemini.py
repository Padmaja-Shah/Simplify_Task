from google import genai
GEMINI_KEY = "AIzaSyADwXvx1LHZl1Ma7uCSpFIB9qbhoVem_AM"
client = genai.Client(api_key=GEMINI_KEY)

for m in client.models.list_models():
    if "generateContent" in m.supported_generation_methods:
        print(m.name)
