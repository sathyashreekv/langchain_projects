import os
from dotenv import load_dotenv
import json
from datetime import datetime

load_dotenv()

class AdvancedLangChainDemo:
    def __init__(self):
        self.conversation_history = []
        self.user_profile = {"name": "", "interests": [], "skill_level": ""}
    
    def chat_with_memory(self, user_input):
        """Feature 1: Conversation Memory"""
        self.conversation_history.append({"user": user_input, "timestamp": datetime.now().isoformat()})
        
        # Mock response with context
        context = f"Based on our conversation history ({len(self.conversation_history)} messages), "
        response = f"{context}here's my response to: '{user_input}'"
        
        self.conversation_history.append({"assistant": response, "timestamp": datetime.now().isoformat()})
        return response
    
    def create_user_profile(self, name, interests, skill_level):
        """Feature 2: Personalized Responses"""
        self.user_profile = {
            "name": name,
            "interests": interests,
            "skill_level": skill_level
        }
        return f"Profile created for {name}! Interests: {', '.join(interests)}, Level: {skill_level}"
    
    def generate_learning_path(self):
        """Feature 3: Personalized Learning Path"""
        if not self.user_profile["name"]:
            return "Please create a user profile first!"
        
        paths = {
            "beginner": ["Variables & Data Types", "Control Flow", "Functions", "Basic Projects"],
            "intermediate": ["OOP Concepts", "APIs", "Databases", "Web Development"],
            "advanced": ["System Design", "Performance Optimization", "Architecture Patterns", "DevOps"]
        }
        
        level = self.user_profile["skill_level"]
        path = paths.get(level, paths["beginner"])
        
        return f"Learning path for {self.user_profile['name']} ({level}):\\n" + "\\n".join([f"{i+1}. {step}" for i, step in enumerate(path)])
    
    def code_reviewer(self, code):
        """Feature 4: Code Review Assistant"""
        issues = []
        suggestions = []
        
        # Simple code analysis
        if "print(" in code and code.count("print(") > 3:
            issues.append("Too many print statements - consider using logging")
        
        if "def " in code and "return" not in code:
            suggestions.append("Consider adding return statements to functions")
        
        if len(code.split("\\n")) > 20:
            suggestions.append("Function might be too long - consider breaking it down")
        
        review = {
            "issues": issues,
            "suggestions": suggestions,
            "score": max(1, 10 - len(issues) - len(suggestions))
        }
        
        return f"Code Review Score: {review['score']}/10\\nIssues: {review['issues']}\\nSuggestions: {review['suggestions']}"
    
    def document_generator(self, code):
        """Feature 5: Auto Documentation"""
        lines = code.split("\\n")
        functions = [line.strip() for line in lines if line.strip().startswith("def ")]
        
        if not functions:
            return "No functions found to document"
        
        docs = "# Auto-Generated Documentation\\n\\n"
        for func in functions:
            func_name = func.split("(")[0].replace("def ", "")
            docs += f"## {func_name}()\\n- Purpose: [Add description]\\n- Parameters: [Add parameters]\\n- Returns: [Add return value]\\n\\n"
        
        return docs
    
    def project_idea_generator(self):
        """Feature 6: Project Ideas Based on Profile"""
        if not self.user_profile["interests"]:
            return "Add interests to your profile for personalized project ideas!"
        
        project_templates = {
            "web": ["Personal Portfolio Website", "Blog Platform", "E-commerce Store"],
            "data": ["Data Visualization Dashboard", "CSV Analyzer", "Weather Data Tracker"],
            "games": ["Text Adventure Game", "Quiz App", "Simple Puzzle Game"],
            "automation": ["File Organizer", "Email Automation", "Web Scraper"]
        }
        
        ideas = []
        for interest in self.user_profile["interests"]:
            if interest.lower() in project_templates:
                ideas.extend(project_templates[interest.lower()])
        
        if not ideas:
            ideas = ["Calculator App", "To-Do List", "Password Generator"]
        
        return "Project Ideas for you:\\n" + "\\n".join([f"• {idea}" for idea in ideas[:3]])
    
    def save_session(self, filename="session.json"):
        """Feature 7: Session Persistence"""
        session_data = {
            "profile": self.user_profile,
            "history": self.conversation_history,
            "timestamp": datetime.now().isoformat()
        }
        
        with open(filename, 'w') as f:
            json.dump(session_data, f, indent=2)
        
        return f"Session saved to {filename}"
    
    def load_session(self, filename="session.json"):
        """Feature 8: Session Loading"""
        try:
            with open(filename, 'r') as f:
                session_data = json.load(f)
            
            self.user_profile = session_data.get("profile", {})
            self.conversation_history = session_data.get("history", [])
            
            return f"Session loaded! Welcome back, {self.user_profile.get('name', 'User')}!"
        except FileNotFoundError:
            return "No saved session found"

def interactive_demo():
    """Interactive demo of all features"""
    demo = AdvancedLangChainDemo()
    
    print("🚀 Advanced LangChain Features Demo")
    print("=" * 40)
    
    while True:
        print("\\nChoose a feature:")
        print("1. Chat with Memory")
        print("2. Create User Profile") 
        print("3. Generate Learning Path")
        print("4. Code Review")
        print("5. Auto Documentation")
        print("6. Project Ideas")
        print("7. Save Session")
        print("8. Load Session")
        print("9. Exit")
        
        choice = input("\\nEnter choice (1-9): ").strip()
        
        if choice == "1":
            msg = input("Your message: ")
            print("Response:", demo.chat_with_memory(msg))
        
        elif choice == "2":
            name = input("Your name: ")
            interests = input("Interests (comma-separated): ").split(",")
            level = input("Skill level (beginner/intermediate/advanced): ")
            print(demo.create_user_profile(name, [i.strip() for i in interests], level))
        
        elif choice == "3":
            print(demo.generate_learning_path())
        
        elif choice == "4":
            print("Paste your code (press Enter twice when done):")
            code_lines = []
            while True:
                line = input()
                if line == "":
                    break
                code_lines.append(line)
            code = "\\n".join(code_lines)
            print(demo.code_reviewer(code))
        
        elif choice == "5":
            print("Paste your code (press Enter twice when done):")
            code_lines = []
            while True:
                line = input()
                if line == "":
                    break
                code_lines.append(line)
            code = "\\n".join(code_lines)
            print(demo.document_generator(code))
        
        elif choice == "6":
            print(demo.project_idea_generator())
        
        elif choice == "7":
            print(demo.save_session())
        
        elif choice == "8":
            print(demo.load_session())
        
        elif choice == "9":
            print("Goodbye! 👋")
            break
        
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    interactive_demo()