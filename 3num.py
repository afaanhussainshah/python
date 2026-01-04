num1 =int(input("Enter number 1 : "))
num2 =int(input("Enter number 2 : "))
num3 =int(input("Enter number 3 : "))


if (num1>num2):
    if(num1>num3):
        print("%d is the greatest number "%(num1))
    else :
        print("%d is the greatest number "%(num3))    
elif (num2>num1) :
    if(num2>num3):
        print("%d is the greatest number "%(num2))
    else :
        print("%d is the greatest number "%(num3)) 
elif(num3>num2):
    if(num3>num1):
        print("%d is the greatest number "%(num3))
    else :
        print("%d is the greatest number "%(num1)) 

        
        