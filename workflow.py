import base64
from agents.image_agent import analyze_image_with_gemini
from agents.detection_agent import detect_abnormalities
from agents.differential_agent import generate_differential_diagnosis
from agents.medicine_agent import suggest_medicines
from agents.evidence_agent import find_evidence
from agents.report_agent import generate_final_report
 
async def run_diagnosis_workflow(image_bytes: bytes, filename: str) -> dict:
    """
    Full 6-agent pipeline:
    1. Image Analysis (Gemini Vision)
    2. Abnormality Detection
    3. Differential Diagnosis
    4. Medicine & Treatment
    5. Evidence from Literature
    6. Final Radiology Report
    """
 
    # Convert image to base64 for Gemini
    image_b64 = base64.b64encode(image_bytes).decode("utf-8")
 
    # Detect image type from filename
    ext = filename.lower().split(".")[-1]
    mime_map = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png",
                "gif": "image/gif", "webp": "image/webp"}
    mime_type = mime_map.get(ext, "image/jpeg")
 
    print("🔍 Step 1: Analyzing image with Gemini Vision...")
    image_analysis = await analyze_image_with_gemini(image_b64, mime_type)
 
    print("⚠️  Step 2: Detecting abnormalities...")
    abnormalities = await detect_abnormalities(image_analysis)
 
    print("🧠 Step 3: Generating differential diagnosis...")
    differential = await generate_differential_diagnosis(image_analysis, abnormalities)
 
    print("💊 Step 4: Suggesting medicines & treatments...")
    medicines = await suggest_medicines(differential)
 
    print("📚 Step 5: Finding medical evidence...")
    evidence = await find_evidence(differential)
 
    print("📋 Step 6: Generating final report...")
    final_report = await generate_final_report(
        image_analysis, abnormalities, differential, medicines, evidence
    )
 
    return {
        "filename": filename,
        "image_analysis": image_analysis,
        "abnormalities": abnormalities,
        "differential_diagnosis": differential,
        "medicines": medicines,
        "evidence": evidence,
        "final_report": final_report,
    }