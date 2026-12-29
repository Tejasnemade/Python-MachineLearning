# Q3. Write a lambda function which accepts two numbers and returns maximun number. 

MaximumNumber = lambda No1, No2 : No1 if No1 > No2 else No2

def Main():
    Value1 = int(input("Enter First number : "))
    Value2 = int(input("Enter Second number : "))  

    Result = MaximumNumber(Value1, Value2)
    
    print("Maximum number is : ", Result)

if __name__ == "__main__":
    Main()