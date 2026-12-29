# Q2. Write a lambda function which accepts one number and returns cube of that number. 

Cube = lambda No : No ** 3

def Main():
    Value = int(input("Enter a number : "))  

    Result = Cube(Value)
    
    print("Cube is : ", Result)

if __name__ == "__main__":
    Main()