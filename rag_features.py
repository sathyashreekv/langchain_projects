import os
from dotenv import load_dotenv
import json
from datetime import datetime

load_dotenv()

class SimpleRAG:
    """Feature: Document-based Q&A (RAG - Retrieval Augmented Generation)"""
    
    def __init__(self):
        self.documents = {}
        self.index = {}
    
    def add_document(self, doc_id, content):
        """Add a document to the knowledge base"""
        self.documents[doc_id] = content
        
        # Simple keyword indexing
        words = content.lower().split()
        for word in words:
            if word not in self.index:
                self.index[word] = []
            if doc_id not in self.index[word]:
                self.index[word].append(doc_id)
        
        return f"Document '{doc_id}' added with {len(words)} words"
    
    def search_documents(self, query):
        """Find relevant documents for a query"""
        query_words = query.lower().split()
        doc_scores = {}
        
        for word in query_words:
            if word in self.index:
                for doc_id in self.index[word]:
                    doc_scores[doc_id] = doc_scores.get(doc_id, 0) + 1
        
        # Sort by relevance score
        relevant_docs = sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)
        return relevant_docs[:3]  # Top 3 most relevant
    
    def answer_question(self, question):
        """Answer question based on documents"""
        relevant_docs = self.search_documents(question)
        
        if not relevant_docs:
            return "No relevant documents found for your question."
        
        context = ""
        for doc_id, score in relevant_docs:
            context += f"From {doc_id}: {self.documents[doc_id][:200]}...\\n\\n"
        
        # Mock answer generation (in real implementation, this would use LLM)
        answer = f"Based on the documents, here's what I found:\\n\\n{context}"
        answer += f"\\nThis answer is based on {len(relevant_docs)} relevant documents."
        
        return answer

class ChatBot:
    """Feature: Multi-turn Conversation with Context"""
    
    def __init__(self):
        self.conversation = []
        self.context_window = 5  # Remember last 5 exchanges
    
    def chat(self, user_input):
        """Chat with context awareness"""
        # Add user input to conversation
        self.conversation.append({"role": "user", "content": user_input, "timestamp": datetime.now()})
        
        # Get recent context
        recent_context = self.conversation[-self.context_window:]
        context_summary = " ".join([msg["content"] for msg in recent_context if msg["role"] == "user"])
        
        # Mock response (in real implementation, this would use LLM with context)
        if "hello" in user_input.lower():
            response = "Hello! How can I help you today?"
        elif "what did i ask" in user_input.lower():
            if len(self.conversation) > 1:
                last_question = [msg for msg in self.conversation if msg["role"] == "user"][-2]["content"]
                response = f"You previously asked: '{last_question}'"
            else:
                response = "This is your first question!"
        else:
            response = f"I understand you're asking about: {user_input}. Based on our conversation context: {context_summary[:100]}..."
        
        # Add response to conversation
        self.conversation.append({"role": "assistant", "content": response, "timestamp": datetime.now()})
        
        return response
    
    def get_conversation_summary(self):
        """Get summary of conversation"""
        user_messages = [msg for msg in self.conversation if msg["role"] == "user"]
        return f"Conversation summary: {len(user_messages)} questions asked, {len(self.conversation)} total messages"

class CodeAssistant:
    """Feature: Code Generation and Analysis"""
    
    def __init__(self):
        self.code_templates = {
            "flask_app": '''from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def home():
    return "Hello World!"

if __name__ == '__main__':
    app.run(debug=True)''',
            
            "data_analysis": '''import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('data.csv')

# Basic analysis
print(df.describe())
print(df.info())

# Simple visualization
df.plot()
plt.show()''',
            
            "api_client": '''import requests
import json

def api_call(url, data=None):
    try:
        response = requests.get(url) if not data else requests.post(url, json=data)
        return response.json()
    except Exception as e:
        return {"error": str(e)}'''
        }
    
    def generate_code(self, project_type):
        """Generate code template"""
        if project_type in self.code_templates:
            return f"# {project_type.upper()} Template\\n\\n{self.code_templates[project_type]}"
        else:
            available = ", ".join(self.code_templates.keys())
            return f"Available templates: {available}"
    
    def analyze_code_complexity(self, code):
        """Analyze code complexity"""
        lines = code.split('\\n')
        non_empty_lines = [line for line in lines if line.strip()]
        
        complexity_score = 0
        complexity_score += len([line for line in non_empty_lines if 'if ' in line or 'elif ' in line]) * 2
        complexity_score += len([line for line in non_empty_lines if 'for ' in line or 'while ' in line]) * 3
        complexity_score += len([line for line in non_empty_lines if 'def ' in line]) * 1
        
        complexity_level = "Low" if complexity_score < 10 else "Medium" if complexity_score < 20 else "High"
        
        return {
            "total_lines": len(lines),
            "code_lines": len(non_empty_lines),
            "complexity_score": complexity_score,
            "complexity_level": complexity_level,
            "functions": len([line for line in non_empty_lines if 'def ' in line])
        }

def demo_all_features():
    """Demo all advanced features"""
    print("🎯 Advanced LangChain Features Demo")
    print("=" * 50)
    
    # 1. RAG Demo
    print("\\n1. 📚 RAG (Document Q&A) Demo")
    rag = SimpleRAG()
    rag.add_document("python_basics", "Python is a programming language. Variables store data. Functions perform tasks.")
    rag.add_document("web_dev", "Flask is a web framework for Python. HTML creates web pages. CSS styles them.")
    
    question = "What is Python?"
    print(f"Question: {question}")
    print(f"Answer: {rag.answer_question(question)[:200]}...")
    
    # 2. ChatBot Demo
    print("\\n2. 💬 Context-Aware Chat Demo")
    bot = ChatBot()
    print("User: Hello!")
    print(f"Bot: {bot.chat('Hello!')}")
    print("User: What's Python?")
    print(f"Bot: {bot.chat('What is Python?')[:100]}...")
    print("User: What did I ask before?")
    print(f"Bot: {bot.chat('What did I ask before?')}")
    
    # 3. Code Assistant Demo
    print("\\n3. 🔧 Code Assistant Demo")
    assistant = CodeAssistant()
    print("Generated Flask template:")
    print(assistant.generate_code("flask_app")[:150] + "...")
    
    sample_code = '''
def calculate_fibonacci(n):
    if n <= 1:
        return n
    else:
        return calculate_fibonacci(n-1) + calculate_fibonacci(n-2)

for i in range(10):
    print(calculate_fibonacci(i))
'''
    analysis = assistant.analyze_code_complexity(sample_code)
    print(f"\\nCode Analysis: {analysis}")
    
    print("\\n✅ All features demonstrated!")
    print("\\n🚀 Next Steps:")
    print("1. Run 'python advanced_features.py' for interactive demo")
    print("2. Modify the code to add your own features")
    print("3. Connect to real Gemini API when quota resets")

if __name__ == "__main__":
    demo_all_features()