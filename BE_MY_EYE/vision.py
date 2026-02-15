from google import genai
from google.genai import types
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def describe_image(image_path):
    with open(image_path, "rb") as f:
        image_bytes = f.read()

    prompt = """
    Describe what is in this image for a blind person.
    Mention:
    - Main objects
    - Their colors
    - Their position (left, right, front)
    - Any possible obstacles
    Keep it under 3 sentences.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            prompt,
            types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),
        ],
    )

    if response.text:
        return response.text
    return "I couldn't get a description for this image."