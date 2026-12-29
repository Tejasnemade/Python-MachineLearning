# Q1. Write a lambda function which accepts one number and returns square of that number. 

Square = lambda No : No * No

def Main():
    Value = int(input("Enter a number : "))  

    Result = Square(Value)
    
    print("Square is : ", Result)

if __name__ == "__main__":
    Main()