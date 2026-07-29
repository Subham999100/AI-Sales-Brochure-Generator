from fastapi import FastAPI
from pydantic import BaseModel
from brochure_service import generate_brochure
app=FastAPI()
class BrochureRequest(BaseModel):
    url:str
@app.get("/")
def home():
    return {"message": "AI Sales Brochure API is running!"}
@app.post("/generate-brochure")
def create_brochure(request: BrochureRequest):
    brochure=generate_brochure(request.url)
    if brochure is None:
        return{
            "success": False,
            "error":"Unable to generate Brochure"
        }
    return{
        "success":True,
        "brochure":brochure
    }
