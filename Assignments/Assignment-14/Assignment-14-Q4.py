# Q4. Write a lambda function which accepts two numbers and returns minimum number. 

MiniimumNumber = lambda No1, No2 : No1 if No1 < No2 else No2

def Main():
    Value1 = int(input("Enter First number : "))
    Value2 = int(input("Enter Second number : "))  

    Result = MiniimumNumber(Value1, Value2)
    
    print("Minimum number is : ", Result)

if __name__ == "__main__":
    Main()