# Q10. Write a lambda function which accepts three number and returns largest number.

CheckLargest = lambda No1, No2, No3 : No1 if No1 >= No2 and No1 >= No3 else No2 if No2 >= No3 else No3

def Main():
    Value1 = int(input("Enter First number : ")) 
    Value2 = int(input("Enter Second number : ")) 
    Value3 = int(input("Enter Third number : "))

    Result = CheckLargest(Value1, Value2, Value3)
    
    print("Largest number is : ", Result)

if __name__ == "__main__":
    Main()