# Q2. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.
# Input: 10, 20
# Output: 20 is greater

def ChkGreater(No1, No2):
    if No1 > No2:
        print(No1, "is greater")
    elif No2 > No1:   
        print(No2, "is greater")
    else:
        print("Both numbers are equal")     

def Main():
    Value1 = int(input("Enter First number : "))
    Value2 = int(input("Enter Second number : "))     

    ChkGreater(Value1, Value2)   

if __name__ == "__main__":
    Main()    