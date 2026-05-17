from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import uvicorn
import os
from workflow import run_diagnosis_workflow
from database import save_report, get_all_reports, get_report_by_id
 
app = FastAPI(title="Medical Imaging AI", version="2.0")
 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
 
# Serve frontend
app.mount("/static", StaticFiles(directory="frontend"), name="static")
 
@app.get("/")
async def serve_frontend():
    return FileResponse("frontend/index.html")
 
@app.post("/analyze")
async def analyze_image(file: UploadFile = File(...)):
    """Main endpoint — receives image, runs full AI pipeline, saves to DB"""
    try:
        image_bytes = await file.read()
        filename = file.filename or "upload.jpg"
 
        # Run the full multi-agent workflow
        result = await run_diagnosis_workflow(image_bytes, filename)
 
        # Save report to MongoDB
        report_id = await save_report(result)
        result["report_id"] = report_id
 
        return {"success": True, "data": result}
 
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
 
@app.get("/reports")
async def list_reports():
    """Get all past reports from MongoDB"""
    reports = await get_all_reports()
    return {"success": True, "data": reports}
 
@app.get("/reports/{report_id}")
async def get_report(report_id: str):
    """Get a specific report by ID"""
    report = await get_report_by_id(report_id)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return {"success": True, "data": report}
 
@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Medical Imaging AI is running"}
 
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)