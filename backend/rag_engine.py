"""
RAGEngine - Manual Database Retrieval Implementation
"""

import json
import difflib
from disease_database import DISEASE_DATABASE, search_by_symptoms

class RAGEngine:
    def __init__(self):
        print("Initializing RAGEngine with MongoDB Atlas...")
        import os
        import pymongo
        from dotenv import load_dotenv
        from sentence_transformers import SentenceTransformer
        
        load_dotenv()
        self.mongo_uri = os.getenv("MONGODB_URI")
        if not self.mongo_uri:
            print("WARNING: MONGODB_URI not found. RAG will fail.")
            
        try:
            self.client = pymongo.MongoClient(self.mongo_uri)
            self.db = self.client["healthcare_db"]
            self.collection = self.db["medical_knowledge"]
            # Ping to verify connection
            self.client.admin.command('ping')
            print("Connected to MongoDB Atlas successfully.")
        except Exception as e:
            print(f"Failed to connect to MongoDB: {e}")

        print("Loading embedding model...")
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Keep disease database for other lookups if needed
        self.database = DISEASE_DATABASE 
        import random
        self.random = random
        
        # Empathetic phrases - More conversational and warm
        self.empathetic_phrases = {
            "symptoms_intro": [
                "I know dealing with health issues can be worrying, but I'm here to support you. Based on what you've described, here is what I found:",
                "I'm really sorry you're feeling this way. It sounds tough. Let's look at the medical possibilities together so you can feel more in control.",
                "Thank you for trusting me with this. Your health is important. Here is an analysis of those symptoms based on my database:",
                "It's completely normal to feel anxious about symptoms like these. I'm here to help you get clarity. Here is what the data suggests:"
            ],
            "general_intro": [
                "I'd love to help you understand that better. Knowledge is power when it comes to health. Here is a compassionate guide:",
                "That's a very important question. I'm here to explain it clearly so you can feel confident. Here are the details:",
                "I'm happy to walk you through this. You're taking a great step by informing yourself. Here is the information:",
                "Let's explore that together. I want to make sure you have all the facts you need. Here is what I know:"
            ],
            "prevention_intro": [
                "I'm so attentive to your well-being! Prevention is such a powerful act of self-care. Here are some protective steps:",
                "It's wonderful that you want to be proactive. Taking care of your future self is amazing. Here are the best ways to stay safe:",
                "I love that you're thinking ahead! Your health deserves this attention. Here is how you can mitigate the risk:",
                "That's a smart mindset! safeguarding your health is a priority. Here are the recommended prevention strategies:"
            ],
            "fallback": [
                "I care about giving you the right answer, and I'm not seeing a perfect match for that right now. However, I can share info on related topics if you like?",
                "I want to be fully transparent with you—I don't have enough specific data on that yet. But I'm learning every day. Is there another condition I can help with?",
                "I'm browsing my library, but I can't find that exact query. I'm sorry about that! Try broader terms, or I can tell you about common similar issues."
            ],
            "gratitude": [
                "You are so welcome! I'm really glad I could be of help to you.",
                "Anytime! Your health journey is important, and I'm honored to support it.",
                "No problem at all! I'm here whenever you need clear health information.",
                "You're welcome! Take good care of yourself."
            ],
            "greetings": [
                "Hello there! I'm SwasthAI. Think of me as your friendly health companion. I'm ready to listen and help with any medical questions you have.",
                "Hi! I hope your day is going well. I'm here to provide you with accurate health info and support. What's on your mind?",
                "Greetings! I'm online and ready to assist. Whether you're feeling under the weather or just curious, feel free to ask me anything.",
                "Hello! I'm here to help you navigate your health questions with care. How can I assist you today?"
            ],
            "followup_general": [
                "I hope that helps clarify things. Would you be interested in learning about prevention tips for {disease} as well?",
                "That covers the basics. Should I share details about the causes of {disease} if you'd like to dig deeper?",
                "Does that answer your question? I can also break down the symptoms of {disease} if you want to double-check?",
                "Understanding is key. Shall we stick with this topic and look at prevention strategies next?"
            ],
            "followup_symptoms": [
                "If these symptoms persist, it's really important to see a doctor. Would you like to know about prevention relative to {disease}?",
                "I know it's a lot to take in. Would sharing some home care tips or causes for {disease} be helpful right now?",
                "It can be tricky to manage these. Would you like to check what typically causes {disease} to better avoid it?",
                "Please keep an eye on how you feel. Shall I list the warning signs for when to seek immediate care?"
            ],
            "followup_prevention": [
                "Being prepared is the best defense. Would you like to know the common symptoms to watch out for, just in case?",
                "Health is a marathon, not a sprint. Shall I explain the underlying causes of {disease} if you're curious?",
                "You're on the right track! Is there another condition you're worried about that you'd like to learn to prevent?",
                "Now that you're armed with prevention tips, would you like to know what the early signs of {disease} look like?"
            ],
            "contextual_followup": [
                "Since we're already chatting about **{disease}**, here is that extra information you asked for:",
                "Continuing on the topic of **{disease}**, here are the details:",
                "I recall you were asking about **{disease}**. Here is what I found on that specific aspect:",
                "Let's add to what we know about **{disease}**. Here is the information:"
            ]
        }

        # Context Memory
        self.last_disease = None

        # Cache for spelling correction
        self.disease_terms = set()
        for key, data in self.database.items():
            self.disease_terms.add(key)
            self.disease_terms.add(data['name'].lower())
            # Add individual words from the name (e.g., "heart", "attack")
            for word in data['name'].lower().split():
                if len(word) > 3: # Ignore small words
                    self.disease_terms.add(word)
        self.disease_terms = list(self.disease_terms)

    def search_database(self, query: str) -> list:
        """
        Uses MongoDB Atlas Vector Search to find relevant documents.
        """
        try:
            # Generate embedding for the query
            query_embedding = self.embedding_model.encode(query).tolist()
            
            # Define the vector search pipeline
            pipeline = [
                {
                    "$vectorSearch": {
                        "index": "vector_index",
                        "path": "embedding",
                        "queryVector": query_embedding,
                        "numCandidates": 100,
                        "limit": 5
                    }
                },
                {
                    "$project": {
                        "_id": 0,
                        "name": 1,
                        "type": 1,
                        "symptoms": 1,
                        "source": 1,
                        "disease_key": 1,
                        "score": { "$meta": "vectorSearchScore" }
                    }
                }
            ]
            
            # Execute search
            results = list(self.collection.aggregate(pipeline))
            
            # Convert to expected format (score, data) tuples
            scored_matches = []
            for res in results:
                disease_key = res.get("disease_key")
                if disease_key and disease_key in DISEASE_DATABASE:
                    full_info = DISEASE_DATABASE[disease_key]
                    # Use the vector score
                    score = res.get("score", 0)
                    scored_matches.append((score * 100, full_info)) 
                
            return scored_matches

        except Exception as e:
            print(f"Error in vector search: {e}")
            return []

    def format_disease_info(self, disease_data: dict, intent: str = "GENERAL") -> str:
        name = disease_data['name']
        type_ = disease_data['type']
        
        response = f"# {name}\n**Condition Type:** {type_}\n\n"
        if 'source' in disease_data:
            response += f"**Source:** {disease_data['source']} ✅\n\n"
        else:
            response += "\n"
        
        if intent == "GENERAL":
            # Show summary
            response += "Here's the breakdown of the most common symptoms:\n"
            response += "\n".join([f"- {s}" for s in disease_data['symptoms'][:5]]) + "\n\n"
            
            response += "**What typically causes this:**\n"
            response += "\n".join([f"- {c}" for c in disease_data['causes'][:5]]) + "\n\n"
            
            response += "**Recommended Prevention Steps:**\n"
            response += "\n".join([f"- {p}" for p in disease_data['prevention'][:5]]) + "\n\n"
            
            response += f"> **Doctor's Note:** {disease_data['when_to_see_doctor']}\n"
            
        elif intent == "Symptoms":
            response += "The most common signs include:\n"
            response += "\n".join([f"- {s}" for s in disease_data['symptoms']]) + "\n"
            
        elif intent == "Causes":
            response += "This is typically triggered by:\n" 
            response += "\n".join([f"- {c}" for c in disease_data['causes']]) + "\n"
            
        elif intent == "Prevention":
            response += "You can lower your risk by following these steps:\n"
            response += "\n".join([f"- {p}" for p in disease_data['prevention']]) + "\n"
            
        return response

    def correct_spelling(self, query: str) -> tuple[str, bool, str]:
        """
        Detects and corrects spelling mistakes in the query.
        Returns: (corrected_query, was_corrected, original_term_corrected)
        """
        query_words = query.lower().split()
        corrected_words = []
        was_corrected = False
        correction_details = ""

        for word in query_words:
            # 1. Check if word is already valid or a common stopword
            common_words = {"tell", "cell", "what", "when", "where", "who", "why", "how", "can", "does", "will", "show", "list", "give", "help"}
            if word in self.disease_terms or len(word) < 4 or word in common_words:
                corrected_words.append(word)
                continue
            
            # 2. Try to find a close match
            matches = difflib.get_close_matches(word, self.disease_terms, n=1, cutoff=0.75) # 0.75 cutoff allows for "diabtes" -> "diabetes"
            
            if matches:
                # We found a correction
                best_match = matches[0]
                corrected_words.append(best_match)
                if best_match != word:
                    was_corrected = True
                    correction_details = f"I assumed you meant '**{best_match}**' instead of '{word}'."
            else:
                corrected_words.append(word)
        
        corrected_query = " ".join(corrected_words)
        return corrected_query, was_corrected, correction_details

    def generate_response(self, query: str) -> str:
        # 0. Spelling Correction
        corrected_query, was_corrected, correction_msg = self.correct_spelling(query)
        
        # Use corrected query for processing if correction happened
        final_query = corrected_query if was_corrected else query

        # Quick check for gratitude/politeness
        query_lower = final_query.lower()
        if any(w in query_lower for w in ["thank", "thanks", "appreciate", "grateful"]):
             return self.random.choice(self.empathetic_phrases["gratitude"]), [] # Return empty list for suggestions

        # Quick check for greetings
        if any(w in query_lower.split() for w in ["hello", "hi", "hey", "greetings", "swasthai"]):
             return self.random.choice(self.empathetic_phrases["greetings"]), ["Tell me about common cold", "What are symptoms of Flu?", "How to prevent Diabetes"]

        # 1. Determine Intent
        query_lower = final_query.lower()
        intent = "GENERAL"
        
        if any(w in query_lower for w in ["symptom", "sign", "indication", "feel"]):
            intent = "Symptoms"
        elif any(w in query_lower for w in ["cause", "reason", "trigger", "origin", "why"]):
            intent = "Causes"
        if any(w in query_lower for w in ["prevent", "avoid", "risk", "stop"]):
            intent = "Prevention"

        # 2. Perform Search First (Always search to see if we have a better match)
        scored_matches = self.search_database(final_query)
        
        # 3. Decide between New Search and Context
        is_contextual = False
        final_matches = []
        
        # Check if we have a strong match (indicating a new topic)
        has_strong_match = False
        if scored_matches and scored_matches[0][0] >= 20:
             has_strong_match = True
        
        intent_fillers = [
            "prevention", "prevent", "causes", "symptoms", "treatment", "cure", 
            "what", "is", "how", "to", "tell", "me", "about", "its", "the", "a", 
            "an", "does", "do", "can", "you", "give", "list", "show", "of", "and", "in"
        ]
        intent_words_count = sum(1 for w in query_lower.split() if w in intent_fillers)
        total_words = len(query_lower.split())
        is_followup_phrasing = (total_words <= intent_words_count + 3) and intent != "GENERAL"

        if has_strong_match:
             # Found a specific disease with high confidence -> Switch topic
             final_matches = [scored_matches[0][1]]
             self.last_disease = final_matches[0] 
             is_contextual = False
             
        elif self.last_disease and is_followup_phrasing:
             # Weak or no match, but looks like a follow-up -> Use context
             final_matches = [self.last_disease]
             is_contextual = True
             
        elif scored_matches:
             # No strong match, not a clear follow-up -> Show best guesses
             final_matches = [m[1] for m in scored_matches[:2]]
             self.last_disease = final_matches[0] 
        else:
             return self.random.choice(self.empathetic_phrases["fallback"]), ["What is Diabetes?", "Symptoms of Malaria", "Prevention of Flu"]

        # Update Context
        self.last_disease = final_matches[0] 

        # 4. Format Response with Empathy and Follow-up
        response_text = ""
        
        # Add Correction Notice
        if was_corrected:
            response_text += f"_{correction_msg}_\n\n"

        # Empathetic Intro
        if is_contextual:
             intro = self.random.choice(self.empathetic_phrases['contextual_followup'])
             response_text += f"{intro.format(disease=self.last_disease['name'])}\n\n"
        elif intent == "Symptoms":
             response_text += f"{self.random.choice(self.empathetic_phrases['symptoms_intro'])}\n\n"
        elif intent == "Prevention":
             response_text += f"{self.random.choice(self.empathetic_phrases['prevention_intro'])}\n\n"
        else: # General or Causes
             response_text += f"{self.random.choice(self.empathetic_phrases['general_intro'])}\n\n"
        
        for disease in final_matches:
            response_text += self.format_disease_info(disease, intent) + "\n---\n"
            
        # Follow-up Question
        disease_name = final_matches[0]['name']
        followup_key = "followup_general"
        
        if intent == "Symptoms":
            followup_key = "followup_symptoms"
        elif intent == "Prevention":
             followup_key = "followup_prevention"
             
        # Pick a random follow-up and format it
        template = self.random.choice(self.empathetic_phrases[followup_key])
        followup_text = template.format(disease=disease_name)
        
        response_text += f"\n**{followup_text}**"

        response_text += "\n\n*Disclaimer: This information is retrieved directly from our medical database and is not a medical diagnosis.*"
        
        # Generate Suggestion Chips based on intent
        suggestions = []
        if intent == "Symptoms":
            suggestions = [f"Causes of {disease_name}", "Home Remedies", "When to see a doctor"]
        elif intent == "Prevention":
            suggestions = [f"Symptoms of {disease_name}", f"Causes of {disease_name}", "When to see a doctor"]
        elif intent == "Causes":
            suggestions = [f"Prevention of {disease_name}", f"Symptoms of {disease_name}"]
        else: # General
            suggestions = [f"Prevention of {disease_name}", f"Symptoms of {disease_name}", f"Causes of {disease_name}"]

        return response_text, suggestions

