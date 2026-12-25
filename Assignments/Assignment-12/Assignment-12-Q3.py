# Q3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

def Calculate(No1, No2):
    Addition = No1 + No2
    print("Addition is :", Addition)
    Subtraction = No1 - No2
    print("Subtraction is :", Subtraction)
    Multiplication = No1 * No2
    print("Multiplication is :", Multiplication)
    Division = No1 / No2
    print("Division is :", Division)


def Main():
    Value1 = int(input("Enter First number : "))   
    Value2 = int(input("Enter Second number : ")) 
    Calculate(Value1, Value2)

if __name__ == "__main__":
    Main() 