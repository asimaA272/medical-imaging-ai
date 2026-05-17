import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from gemini_client import gemini_vision
 
async def analyze_image_with_gemini(image_b64: str, mime_type: str) -> str:
    """Agent 1 — Analyze the medical image using Gemini Vision"""
 
    prompt = """You are an expert radiologist and medical imaging specialist.
    
Analyze this medical image carefully and provide:
1. IMAGE TYPE: What kind of medical image is this? (X-Ray, MRI, CT Scan, Ultrasound, Pathology slide, Skin lesion, Eye scan, etc.)
2. BODY PART: Which body part or organ is shown?
3. IMAGE QUALITY: Is the image quality adequate for diagnosis?
4. KEY OBSERVATIONS: List all visible structures, densities, patterns, and features
5. NOTABLE FINDINGS: Any areas that stand out — masses, opacities, fractures, lesions, asymmetry, etc.
 
Be precise and use proper medical terminology. If this is not a medical image, clearly state that."""
 
    result = await gemini_vision(image_b64, mime_type, prompt)
    return result
 