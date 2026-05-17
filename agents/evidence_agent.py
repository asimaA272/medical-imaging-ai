import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from gemini_client import gemini_text
 
async def find_evidence(differential_diagnosis: str) -> str:
    """Agent 5 — Find supporting medical evidence and references"""
 
    prompt = f"""You are a medical researcher with expertise in evidence-based medicine.
 
Based on this differential diagnosis:
{differential_diagnosis}
 
Provide relevant medical evidence and literature:
 
1. KEY CLINICAL STUDIES: Mention 3-5 relevant studies/trials for the primary diagnosis
   - Study name/description
   - Key findings
   - Clinical relevance
 
2. DIAGNOSTIC CRITERIA: Official diagnostic criteria for primary diagnosis (e.g., WHO, DSM, AHA guidelines)
 
3. PREVALENCE & EPIDEMIOLOGY:
   - How common is this condition?
   - Which populations are most affected?
   - Risk factors
 
4. PROGNOSIS:
   - Expected outcomes with treatment
   - Expected outcomes without treatment
   - 5-year survival rates if applicable
 
5. LATEST GUIDELINES: Current treatment guidelines (mention the source organization)
 
6. RECOMMENDED READING:
   - Key medical textbook references
   - Relevant journal names (Radiology, NEJM, Lancet, etc.)
 
Note: Provide general medical knowledge. Actual PubMed searches require separate API integration."""
 
    result = await gemini_text(prompt)
    return result
 