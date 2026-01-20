import os
import json
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

class PersonalLearningAssistant:
    """
    Real-world project: Personal Learning Assistant
    Combines multiple LangChain features into one useful app
    """
    
    def __init__(self):
        self.user_data = self.load_user_data()
        self.learning_sessions = []
        self.knowledge_base = {}
        
    def load_user_data(self):
        """Load user data from file"""
        try:
            with open('user_profile.json', 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {
                "name": "",
                "learning_goals": [],
                "completed_topics": [],
                "skill_assessments": {},
                "study_streak": 0,
                "total_study_time": 0
            }
    
    def save_user_data(self):
        """Save user data to file"""
        with open('user_profile.json', 'w') as f:
            json.dump(self.user_data, f, indent=2)
    
    def setup_profile(self, name, goals):
        """Initial profile setup"""
        self.user_data["name"] = name
        self.user_data["learning_goals"] = goals
        self.save_user_data()
        return f"Welcome {name}! Your learning goals: {', '.join(goals)}"
    
    def add_knowledge(self, topic, content):
        """Add knowledge to personal knowledge base"""
        self.knowledge_base[topic] = {
            "content": content,
            "added_date": datetime.now().isoformat(),
            "review_count": 0
        }
        return f"Added knowledge about '{topic}'"
    
    def start_learning_session(self, topic):
        """Start a focused learning session"""
        session = {
            "topic": topic,
            "start_time": datetime.now(),
            "notes": [],
            "questions": [],
            "completed": False
        }
        self.learning_sessions.append(session)
        return f"Started learning session on '{topic}'. Session ID: {len(self.learning_sessions) - 1}"
    
    def add_session_note(self, session_id, note):
        """Add note to current learning session"""
        if session_id < len(self.learning_sessions):
            self.learning_sessions[session_id]["notes"].append({
                "note": note,
                "timestamp": datetime.now().isoformat()
            })
            return "Note added to session"
        return "Invalid session ID"
    
    def ask_question(self, session_id, question):
        """Ask question during learning session"""
        if session_id < len(self.learning_sessions):
            # Mock answer generation (would use real LLM)
            topic = self.learning_sessions[session_id]["topic"]
            
            # Check knowledge base first
            if topic in self.knowledge_base:
                context = self.knowledge_base[topic]["content"]
                answer = f"Based on your notes about {topic}: {context[:100]}... [This would be a real AI response]"
            else:
                answer = f"I don't have specific notes about {topic} yet. [This would be a real AI response about {question}]"
            
            self.learning_sessions[session_id]["questions"].append({
                "question": question,
                "answer": answer,
                "timestamp": datetime.now().isoformat()
            })
            return answer
        return "Invalid session ID"
    
    def complete_session(self, session_id, duration_minutes):
        """Complete learning session and update progress"""
        if session_id < len(self.learning_sessions):
            session = self.learning_sessions[session_id]
            session["completed"] = True
            session["duration"] = duration_minutes
            session["end_time"] = datetime.now()
            
            # Update user progress
            topic = session["topic"]
            if topic not in self.user_data["completed_topics"]:
                self.user_data["completed_topics"].append(topic)
            
            self.user_data["total_study_time"] += duration_minutes
            self.user_data["study_streak"] += 1
            
            self.save_user_data()
            
            return f"Session completed! Studied {topic} for {duration_minutes} minutes. Total study time: {self.user_data['total_study_time']} minutes"
        return "Invalid session ID"
    
    def get_progress_report(self):
        """Generate progress report"""
        completed = len(self.user_data["completed_topics"])
        total_goals = len(self.user_data["learning_goals"])
        progress_percent = (completed / total_goals * 100) if total_goals > 0 else 0
        
        report = f"""
📊 Learning Progress Report for {self.user_data['name']}
{'=' * 50}
🎯 Goals Progress: {completed}/{total_goals} ({progress_percent:.1f}%)
⏱️  Total Study Time: {self.user_data['total_study_time']} minutes
🔥 Study Streak: {self.user_data['study_streak']} sessions
📚 Completed Topics: {', '.join(self.user_data['completed_topics'])}
📝 Total Sessions: {len(self.learning_sessions)}
💡 Knowledge Base: {len(self.knowledge_base)} topics stored
"""
        return report
    
    def get_study_recommendations(self):
        """Get personalized study recommendations"""
        remaining_goals = [goal for goal in self.user_data["learning_goals"] 
                          if goal not in self.user_data["completed_topics"]]
        
        if not remaining_goals:
            return "🎉 Congratulations! You've completed all your learning goals!"
        
        recommendations = f"""
🎯 Study Recommendations:
{'=' * 30}
Next topics to focus on:
"""
        for i, goal in enumerate(remaining_goals[:3], 1):
            recommendations += f"{i}. {goal}\\n"
        
        # Add time-based recommendations
        avg_session_time = self.user_data['total_study_time'] / max(1, len(self.learning_sessions))
        recommendations += f"\\n💡 Recommended session length: {int(avg_session_time)} minutes\\n"
        
        return recommendations

def interactive_learning_assistant():
    """Interactive demo of the Personal Learning Assistant"""
    assistant = PersonalLearningAssistant()
    
    print("🎓 Personal Learning Assistant")
    print("=" * 40)
    
    # Check if user profile exists
    if not assistant.user_data["name"]:
        print("First time setup!")
        name = input("Enter your name: ")
        goals_input = input("Enter learning goals (comma-separated): ")
        goals = [goal.strip() for goal in goals_input.split(",")]
        print(assistant.setup_profile(name, goals))
    else:
        print(f"Welcome back, {assistant.user_data['name']}!")
    
    while True:
        print("\\nWhat would you like to do?")
        print("1. Start Learning Session")
        print("2. Add Knowledge Note")
        print("3. View Progress Report")
        print("4. Get Study Recommendations")
        print("5. Complete Session")
        print("6. Exit")
        
        choice = input("\\nChoice (1-6): ").strip()
        
        if choice == "1":
            topic = input("What topic are you studying? ")
            session_id = assistant.start_learning_session(topic)
            print(session_id)
            
            # Interactive session
            while True:
                action = input("\\n[N]ote, [Q]uestion, or [D]one with session? ").lower()
                if action == 'n':
                    note = input("Enter your note: ")
                    print(assistant.add_session_note(len(assistant.learning_sessions) - 1, note))
                elif action == 'q':
                    question = input("What's your question? ")
                    answer = assistant.ask_question(len(assistant.learning_sessions) - 1, question)
                    print(f"Answer: {answer}")
                elif action == 'd':
                    break
        
        elif choice == "2":
            topic = input("Topic: ")
            content = input("Knowledge content: ")
            print(assistant.add_knowledge(topic, content))
        
        elif choice == "3":
            print(assistant.get_progress_report())
        
        elif choice == "4":
            print(assistant.get_study_recommendations())
        
        elif choice == "5":
            if assistant.learning_sessions:
                session_id = len(assistant.learning_sessions) - 1
                duration = int(input("How many minutes did you study? "))
                print(assistant.complete_session(session_id, duration))
            else:
                print("No active sessions to complete")
        
        elif choice == "6":
            print("Happy learning! 📚")
            break

if __name__ == "__main__":
    interactive_learning_assistant()