# Q8. Write a lambda function which accepts two number and returns addition.

Addition = lambda No1, No2 : No1 + No2

def Main():
    Value1 = int(input("Enter First number : ")) 
    Value2 = int(input("Enter Second number : ")) 

    Result = Addition(Value1, Value2)
    
    print("Addition is : ", Result)

if __name__ == "__main__":
    Main()