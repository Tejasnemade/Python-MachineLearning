# Q5. Write a program which accepts one number and checks whether it is divisible by 3 and 5.

def CheckDivisible(No1):
    if No1 % 3 == 0 and No1 % 5 == 0:
        print(No1, "is divisible by 3 and 5")
    else:
        print(No1, "is not divisible by 3 and 5")    

def Main():
    Value = int(input("Enter a number : "))    
    CheckDivisible(Value)

if __name__ == "__main__":
    Main() 