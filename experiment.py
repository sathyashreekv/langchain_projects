class Experimentlangchain:
    def __init__(self):
        self.history=[]
    def remember(self,user_msg,ai_response):
        self.history.append({"user":user_msg,"ai":ai_response})
    def get_context(self):
        return self.history[-5:]
class Rag:
    def __init__(self):
        self.documents={}
    def add_document(self,name,text):
        self.documents[name]=text
        return f"Added document:{name}"
    def search(self,question):
        question_words=question.lower().split()
        matches=[]
        for doc_name,doc_text in self.documents.items():
            score=0
            for word in question_words:
                if word in doc_text.lower():
                    score+=1
            if score>0:
                matches.append((doc_name,score))
        return matches
    def answer_question(self,question):
        matches=self.search(question)
        if not matches:
            return "Sorry, I don't know about this "
        best_match=max(matches,key=lambda x:x[1])
        doc_name=best_match[0]
        return f"Based on {doc_name}: {self.documents[doc_name][:100]}..."

    
   
    
    


demo=Experimentlangchain()
demo.remember("hello", "hi there!")
print(demo.get_context())
r1=Rag()
print(r1.add_document("python_tutorial", "Python is a high level programming language"))
print(r1.add_document("java_tutorial", "Java is a class based object oriented programming language"))
print(r1.search("python"))
print(r1.answer_question("what is python"))





