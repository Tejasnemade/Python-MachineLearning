# Q4. Write a program which accepts one number and prints binary equivalent.

def BinaryEquivalent(No):
    binary = ""

    while No > 0:
        Result = No % 2
        binary = str(Result) + binary
        No = No // 2

    print(binary)

def Main():
    Value = int(input("Enter a number : "))  
    BinaryEquivalent(Value)

if __name__ == "__main__":
    Main() 