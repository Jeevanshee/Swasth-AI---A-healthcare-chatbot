import json
import os
from datetime import datetime
from typing import List, Dict, Optional
from pydantic import BaseModel

DATA_FILE = "user_data.json"

class Appointment(BaseModel):
    id: str
    doctor_name: str
    date: str
    time: str
    reason: str
    status: str = "Upcoming" # Upcoming, Completed, Cancelled

class MedicalRecord(BaseModel):
    id: str
    date: str
    type: str # Report, Prescription, Lab Test, etc.
    description: str
    doctor_name: Optional[str] = None
    file_url: Optional[str] = None # Placeholder for now

class UserProfile(BaseModel):
    email: str
    name: str = "Guest User"
    age: Optional[int] = None
    blood_group: Optional[str] = None
    appointments: List[Appointment] = []
    medical_records: List[MedicalRecord] = []

class ProfileEngine:
    def __init__(self):
        self.data_file = DATA_FILE
        self._load_data()

    def _load_data(self):
        if not os.path.exists(self.data_file):
            self.data = {}
            self._save_data()
        else:
            try:
                with open(self.data_file, 'r') as f:
                    self.data = json.load(f)
            except json.JSONDecodeError:
                self.data = {}

    def _save_data(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=4)

    def get_profile(self, email: str) -> UserProfile:
        if email not in self.data:
            # Create default profile if not exists
            new_profile = UserProfile(email=email).dict()
            self.data[email] = new_profile
            self._save_data()
            return UserProfile(**new_profile)
        return UserProfile(**self.data[email])

    def add_appointment(self, email: str, appointment: Appointment) -> UserProfile:
        if email not in self.data:
            self.get_profile(email) # Ensure user exists
        
        # Generate ID if missing (simple timestamp based)
        if not appointment.id:
            appointment.id = f"apt_{int(datetime.now().timestamp())}"
            
        self.data[email]["appointments"].append(appointment.dict())
        self._save_data()
        return UserProfile(**self.data[email])

    def add_record(self, email: str, record: MedicalRecord) -> UserProfile:
        if email not in self.data:
            self.get_profile(email)

        if not record.id:
            record.id = f"rec_{int(datetime.now().timestamp())}"

        self.data[email]["medical_records"].append(record.dict())
        self._save_data()
        return UserProfile(**self.data[email])

    def update_profile_details(self, email: str, updates: Dict) -> UserProfile:
        if email not in self.data:
            self.get_profile(email)
            
        # Update allowed fields
        for key in ["name", "age", "blood_group"]:
            if key in updates:
                self.data[email][key] = updates[key]
                
        self._save_data()
        return UserProfile(**self.data[email])
    def delete_appointment(self, email: str, appointment_id: str) -> UserProfile:
        if email in self.data:
            self.data[email]["appointments"] = [
                apt for apt in self.data[email]["appointments"] if apt["id"] != appointment_id
            ]
            self._save_data()
            return UserProfile(**self.data[email])
        return self.get_profile(email)

    def delete_record(self, email: str, record_id: str) -> UserProfile:
        if email in self.data:
            self.data[email]["medical_records"] = [
                rec for rec in self.data[email]["medical_records"] if rec["id"] != record_id
            ]
            self._save_data()
            return UserProfile(**self.data[email])
        return self.get_profile(email)
