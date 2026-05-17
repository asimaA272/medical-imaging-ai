import google.generativeai as genai
import os
 
# Configure Gemini once
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
genai.configure(api_key="AIzaSyCTn0TeawHaWOFvLY5pxRgcUynkuD4gzsA")
 
# Use gemini-1.5-flash — FREE tier, fast, supports vision
TEXT_MODEL = genai.GenerativeModel(
    "gemini-1.5-flash-latest"
)

VISION_MODEL = genai.GenerativeModel(
    "gemini-1.5-flash-latest"
)
async def gemini_text(prompt: str) -> str:
    """Call Gemini for text-only tasks"""
    response = TEXT_MODEL.generate_content(prompt)
    return response.text.strip()
 
async def gemini_vision(image_b64: str, mime_type: str, prompt: str) -> str:
    """Call Gemini with image + text prompt"""
    import google.generativeai as genai
    from google.generativeai.types import HarmCategory, HarmBlockThreshold
 
    image_part = {
        "inline_data": {
            "mime_type": mime_type,
            "data": image_b64,
        }
    }
 
    response = VISION_MODEL.generate_content(
        [image_part, prompt],
        safety_settings={
            HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE,
        }
    )
    return response.text.strip()