from google import genai
from django.conf import settings

def get_gemini_response(user_input):

    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=user_input,
    )

    return response.text
