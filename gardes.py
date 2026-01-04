

marks = int(input("Enter your makrs to check your gardes"))

if (marks>=90) :
    grade= "A"
elif(90> marks >= 80):
    grade="B"    
elif(80> marks >= 70):
    grade="C"
else:
    grade="D"    
print(grade)