# Q5. Write a lambda function which accepts one number and returns True if number is even otherwise False.

CheckEven = lambda No1 : No1 % 2 == 0

def Main():
    Value = int(input("Enter a number : ")) 

    Result = CheckEven(Value)
    
    print(Result)

if __name__ == "__main__":
    Main()