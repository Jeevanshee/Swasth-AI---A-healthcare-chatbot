from profile_engine import ProfileEngine, Appointment

engine = ProfileEngine()
email = "test_delete@example.com"
# Setup
engine.get_profile(email)
# Add apt
apt = Appointment(id="test_id_1", doctor_name="Dr Test", date="2025-01-01", time="10:00", reason="Test")
engine.add_appointment(email, apt)

print("Before delete:", len(engine.get_profile(email).appointments))

# Delete
engine.delete_appointment(email, "test_id_1")

print("After delete:", len(engine.get_profile(email).appointments))

# Verify
profile = engine.get_profile(email)
found = any(a.id == "test_id_1" for a in profile.appointments)
print("Found deleted item:", found)
