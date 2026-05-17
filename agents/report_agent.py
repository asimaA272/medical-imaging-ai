import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from gemini_client import gemini_text
from datetime import datetime
 
async def generate_final_report(
    image_analysis: str,
    abnormalities: str,
    differential: str,
    medicines: str,
    evidence: str,
) -> str:
    """Agent 6 — Generate final structured radiology/medical report"""
 
    today = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
 
    prompt = f"""You are a senior radiologist writing a formal medical report.
 
Compile all findings into a professional medical report:
 
FINDINGS SUMMARY:
- Image Analysis: {image_analysis[:500]}
- Abnormalities: {abnormalities[:500]}
- Differential: {differential[:500]}
- Treatment: {medicines[:300]}
- Evidence: {evidence[:300]}
 
Write a formal RADIOLOGY REPORT in this exact format:
 
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
         MEDICAL IMAGING AI REPORT
         Generated: {today}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
 
CLINICAL INDICATION:
[State the reason for imaging based on findings]
 
TECHNIQUE:
[Describe the imaging modality and technique used]
 
FINDINGS:
[Detailed description of all imaging findings in professional medical language]
 
IMPRESSION:
[Numbered list of most important diagnoses/findings, most significant first]
 
RECOMMENDATIONS:
[Specific follow-up actions, additional imaging, or clinical correlation needed]
 
URGENCY LEVEL: [STAT / URGENT / ROUTINE]
 
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ DISCLAIMER: This AI-generated report is for educational purposes only and 
does NOT replace professional medical diagnosis. Always consult a qualified 
physician or radiologist for clinical decisions.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"""
 
    result = await gemini_text(prompt)
    return result
 