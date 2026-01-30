
import random

class MentalHealthEngine:
    def __init__(self):
        self.breathing_exercises = [
            "🌬️ **4-7-8 Breathing**: Inhale for 4s, hold for 7s, exhale for 8s. Repeat 4 times.",
            "🌬️ **Box Breathing**: Inhale 4s, hold 4s, exhale 4s, hold 4s. Repeat.",
            "🌬️ **Deep Belly Breathing**: Put a hand on your belly. Inhale deeply so your hand rises. Exhale slowly.",
        ]
        self.mood_checkins = [
            "How are you feeling right now on a scale of 1-10? 💙",
            "It's okay to not be okay. Do you want to talk about what's bothering you?",
            "I'm here for you. Would you like to try a quick breathing exercise?",
        ]
        self.emergency_msg = "⚠️ **If you are in severe distress or thinking of harming yourself, please call a suicide helpline or emergency services immediately.** You are not alone, and help is available."

    def get_support(self, query: str) -> str:
        query_lower = query.lower()
        
        # Emergency check
        if any(w in query_lower for w in ["suicide", "kill myself", "end my life", "harm myself", "die", "death"]):
             return self.emergency_msg
        
        # Anxiety/Stress
        if any(w in query_lower for w in ["anxious", "anxiety", "stress", "panic", "worried", "nervous"]):
            exercise = random.choice(self.breathing_exercises)
            return f"I hear you. Anxiety can be overwhelming, but we can manage it together. 💙\n\nTry this simple exercise:\n\n{exercise}\n\nHow does that feel?"

        # Sadness/Depression
        if any(w in query_lower for w in ["sad", "depressed", "lonely", "unhappy", "cry", "crying"]):
             return f"I'm sorry you're feeling this way. 💙\n\n{random.choice(self.mood_checkins)}\n\nRemember, I'm here to listen."

        # Sleep
        if any(w in query_lower for w in ["sleep", "insomnia", "awake", "tired"]):
            return "Sleep is so important for your mind. 😴\n\nTry avoiding screens for 30 mins before bed, and maybe try the **4-7-8 Breathing** technique to relax your body. Would you like me to guide you through it?"

        # Default supportive message
        return "I'm here to support your mental well-being. 💙 You can ask me for breathing exercises, sleep tips, or just share how you're feeling."
