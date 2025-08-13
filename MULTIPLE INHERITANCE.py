class Coder:
    def language(self):
        print("C++ is favourite language for coders")
    
class Developer:
    def language(self):
        print("Python is futuristic programming language")
class Industry(Developer,Coder):
    print("Software Industry requires both Developer and Coder")
p=Industry()
p.language()
print(Industry.mro())
        
