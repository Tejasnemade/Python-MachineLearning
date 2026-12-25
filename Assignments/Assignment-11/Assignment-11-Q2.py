# Q2. Write a program which accepts one number and prints count of digits in that number.
# Input: 7521
# Output: 4

def CountOfNumber(No1):
    print(len(No1))

def Main():
    Value = input("Enter a number : ")   
    CountOfNumber(Value)

if __name__ == "__main__":
    Main() 