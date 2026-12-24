# Q1. Write a program which accepts one number and printa multiplication table of that number.
# Input: 4
# Output: 4 8 12 16, 20 24 28 32 36 40

def PrintMultiplicationTableOfNumber(No1):
    for i in range(10):
        Ans = No1 * (i + 1)
        print(Ans, end=" ")

def Main():
    Value = int(input("Enter a number : "))    
    PrintMultiplicationTableOfNumber(Value)

if __name__ == "__main__":
    Main() 