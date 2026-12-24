# Q3. Write a program which accepts one number and prints factorial of that number.
# Input: 5
# Output: 120

def Factorial(No1):
    Ans = 1
    for i in range(1, No1+1):
        Ans = Ans * i
    print(Ans)

def Main():
    Value = int(input("Enter a number : "))    
    Factorial(Value)

if __name__ == "__main__":
    Main() 