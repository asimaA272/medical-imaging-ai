import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from gemini_client import gemini_text
 
async def generate_differential_diagnosis(image_analysis: str, abnormalities: str) -> str:
    """Agent 3 — Generate differential diagnosis"""
 
    prompt = f"""You are a senior physician creating a differential diagnosis.
 
Image Analysis:
{image_analysis}
 
Detected Abnormalities:
{abnormalities}
 
Generate a comprehensive differential diagnosis:
 
1. PRIMARY DIAGNOSIS: Most likely condition (with probability %)
2. DIFFERENTIAL DIAGNOSES: List 3-5 alternative diagnoses with probability %
3. SUPPORTING EVIDENCE: For each diagnosis, what findings support it?
4. AGAINST EVIDENCE: What findings argue against each diagnosis?
5. RECOMMENDED TESTS: Additional tests to confirm/rule out diagnoses
6. URGENCY: How urgently should this patient be seen by a specialist?
7. SPECIALIST REFERRAL: Which type of specialist should see this patient?
 
Be thorough but clear. Always note that final diagnosis requires clinical correlation."""
 
    result = await gemini_text(prompt)
    return result
 