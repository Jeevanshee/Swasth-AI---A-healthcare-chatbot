from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
from typing import List, Optional
from rag_engine import RAGEngine
from symptom_checker import SymptomChecker
from chat_history import ChatHistoryManager
from diet_engine import DietEngine
from medicine_engine import MedicineEngine
from mental_health_engine import MentalHealthEngine
from profile_engine import ProfileEngine, Appointment, MedicalRecord, UserProfile
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Healthcare Chatbot API")

# CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize engines
print("Initializing Engines...")
rag_engine = RAGEngine()
symptom_checker = SymptomChecker()
history_manager = ChatHistoryManager()
diet_engine = DietEngine()
medicine_engine = MedicineEngine()
mental_health_engine = MentalHealthEngine()
profile_engine = ProfileEngine()
print("Engines Initialized.")

# Models
class ChatRequest(BaseModel):
    message: str
    user_email: str # Simple auth identifier

class ChatResponse(BaseModel):
    response: str
    suggestions: List[str] = []

class SymptomCheckRequest(BaseModel):
    symptoms: List[str]

class SymptomCheckResponse(BaseModel):
    possible_conditions: List[str]
    advice: str
    disclaimer: str

class DietPlanRequest(BaseModel):
    condition: str
    is_vegetarian: bool = False
    goal_type: Optional[str] = "health" # health, lose, gain
    target_kg: Optional[float] = 0.0

class DietPlanResponse(BaseModel):
    found: bool
    plan: Optional[dict] = None
    all_conditions: Optional[List[str]] = None

class MedicineInfoRequest(BaseModel):
    medicine_name: str

class MedicineInteractionRequest(BaseModel):
    medicine_one: str
    medicine_two: str

class AppointmentRequest(BaseModel):
    user_email: str
    appointment: Appointment

class RecordRequest(BaseModel):
    user_email: str
    record: MedicalRecord

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "Healthcare Chatbot Backend"}

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    try:
        # Save User Message
        history_manager.add_message(request.user_email, "user", request.message)
        
        response_text = ""
        
        # 1. Check for Mental Health Context
        mental_health_response = mental_health_engine.get_support(request.message)
        if "support your mental well-being" not in mental_health_response: # If it returned a specific response
            response_text = mental_health_response
            suggestions = []
        else:
            # 2. Default to RAG
            response_text, suggestions = rag_engine.generate_response(request.message)
        
        # Save Bot Response
        history_manager.add_message(request.user_email, "bot", response_text)
        
        return {"response": response_text, "suggestions": suggestions}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history/{user_email}")
def get_history(user_email: str):
    return history_manager.get_history(user_email)

@app.delete("/history/{user_email}")
def clear_history(user_email: str):
    history_manager.clear_history(user_email)
    return {"status": "cleared"}

@app.post("/symptom_check", response_model=SymptomCheckResponse)
def symptom_check_endpoint(request: SymptomCheckRequest):
    try:
        result = symptom_checker.check_symptoms(request.symptoms)
        # TODO: integrate RAG for detailed explanation of results
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/diet-plan", response_model=DietPlanResponse)
def diet_plan_endpoint(request: DietPlanRequest):
    plan = diet_engine.get_diet_plan(
        request.condition, 
        check_veg=request.is_vegetarian,
        goal_type=request.goal_type,
        target_kg=request.target_kg
    )
    if plan:
        return {"found": True, "plan": plan}
    else:
        return {
            "found": False, 
            "all_conditions": diet_engine.get_all_conditions()
        }

@app.post("/medicine/info")
def get_medicine_info(request: MedicineInfoRequest):
    info = medicine_engine.get_medicine_info(request.medicine_name)
    if info:
        return {"found": True, "data": info}
    return {"found": False, "message": "Medicine not found in database."}

@app.post("/medicine/check-interaction")
def check_interaction(request: MedicineInteractionRequest):
    return medicine_engine.check_interaction(request.medicine_one, request.medicine_two)

# --- Profile Endpoints ---

@app.get("/profile/{user_email}", response_model=UserProfile)
def get_profile(user_email: str):
    return profile_engine.get_profile(user_email)

@app.post("/profile/appointment", response_model=UserProfile)
def add_appointment(request: AppointmentRequest):
    return profile_engine.add_appointment(request.user_email, request.appointment)

@app.post("/profile/record", response_model=UserProfile)
def add_record(request: RecordRequest):
    return profile_engine.add_record(request.user_email, request.record)

@app.delete("/profile/appointment/{user_email}/{appointment_id}", response_model=UserProfile)
def delete_appointment(user_email: str, appointment_id: str):
    return profile_engine.delete_appointment(user_email, appointment_id)

@app.delete("/profile/record/{user_email}/{record_id}", response_model=UserProfile)
def delete_record(user_email: str, record_id: str):
    return profile_engine.delete_record(user_email, record_id)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
