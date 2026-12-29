# Q6. Write a lambda function which accepts one number and returns True if number is odd otherwise False.

CheckOdd = lambda No1 : No1 % 2 != 0

def Main():
    Value = int(input("Enter a number : ")) 

    Result = CheckOdd(Value)
    
    print(Result)

if __name__ == "__main__":
    Main()