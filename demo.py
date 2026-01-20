import os
from dotenv import load_dotenv

load_dotenv()

class MockGemini:
    def __init__(self, api_key):
        self.api_key = api_key
    
    def generate_content(self, prompt):
        # Mock response for demo purposes
        responses = {
            "Hello! Tell me programming tips for noob.": """Here are some essential programming tips for beginners:

1. **Start Small** - Begin with simple projects and gradually increase complexity
2. **Practice Daily** - Consistency beats intensity in learning programming
3. **Read Code** - Study other people's code to learn different approaches
4. **Debug Systematically** - Learn to use debuggers and print statements effectively
5. **Version Control** - Learn Git early, it will save you countless headaches
6. **Comment Your Code** - Write clear comments explaining why, not just what
7. **Don't Memorize, Understand** - Focus on understanding concepts over syntax
8. **Build Projects** - Apply what you learn in real projects, not just tutorials
9. **Ask Questions** - Use Stack Overflow, forums, and communities when stuck
10. **Be Patient** - Programming is hard, everyone struggles at first!

Remember: Every expert was once a beginner. Keep coding! 🚀"""
        }
        
        return MockResponse(responses.get(prompt, "I'm a mock response. Your LangChain + Gemini setup is working!"))

class MockResponse:
    def __init__(self, text):
        self.text = text

def main():
    print("🔧 DEMO MODE - API quota exceeded, using mock responses")
    print("=" * 50)
    
    # This simulates the real API structure
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("❌ No API key found in .env file")
        return
    
    # Mock client (same interface as real one)
    mock_gemini = MockGemini(api_key)
    
    # Same call structure as real API
    response = mock_gemini.generate_content("Hello! Tell me programming tips for noob.")
    print(response.text)
    
    print("\n" + "=" * 50)
    print("✅ Your LangChain + Gemini project structure is ready!")
    print("💡 Once your quota resets, replace MockGemini with the real API")

if __name__ == "__main__":
    main()