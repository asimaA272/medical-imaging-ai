import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from gemini_client import gemini_text
 
async def detect_abnormalities(image_analysis: str) -> str:
    """Agent 2 — Detect and classify abnormalities from image analysis"""
 
    prompt = f"""You are a specialist in detecting medical abnormalities.
 
Based on this image analysis:
{image_analysis}
 
Identify and classify ALL abnormalities:
 
1. ABNORMALITIES DETECTED: List each one with location and description
2. SEVERITY LEVEL: For each abnormality — Critical / High / Moderate / Low / Normal
3. CONFIDENCE LEVEL: High / Medium / Low confidence for each finding
4. URGENT FLAGS: Any findings requiring immediate medical attention?
5. NORMAL FINDINGS: What appears normal in this image?
 
Format your response clearly with numbered lists. If no abnormalities found, state "No significant abnormalities detected" with explanation."""
 
    result = await gemini_text(prompt)
    return result
 