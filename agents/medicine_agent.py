import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from gemini_client import gemini_text
 
async def suggest_medicines(differential_diagnosis: str) -> str:
    """Agent 4 — Suggest medicines, dosages, and treatment plan"""
 
    prompt = f"""You are an experienced clinical pharmacologist and treatment specialist.
 
Based on this differential diagnosis:
{differential_diagnosis}
 
Provide a comprehensive treatment plan:
 
1. FIRST-LINE MEDICATIONS:
   - Drug name (generic + brand)
   - Dosage & frequency
   - Duration
   - Route (oral/IV/topical)
   - Purpose
 
2. SECOND-LINE / ALTERNATIVE MEDICATIONS (if first-line fails):
   - Same format as above
 
3. SUPPORTIVE TREATMENT:
   - Symptomatic relief medications
   - Vitamins/supplements if needed
 
4. TREATMENT PLAN:
   - Immediate steps (first 24-48 hours)
   - Short-term management (1-4 weeks)
   - Long-term management (if chronic condition)
 
5. LIFESTYLE MODIFICATIONS:
   - Diet recommendations
   - Activity restrictions/recommendations
   - Follow-up schedule
 
6. CONTRAINDICATIONS & WARNINGS:
   - Common drug interactions to avoid
   - Special precautions
 
⚠️ DISCLAIMER: These are educational suggestions only. Always consult a licensed physician before taking any medication. Dosages may vary based on patient age, weight, kidney/liver function, and other factors."""
 
    result = await gemini_text(prompt)
    return result
 