# Q4. Write a program which accepts one number and prints that many numbers starting from 1.
# Input: 5
# Output: 1 2 3 4 5

def PrintAscendingNumbers(No1):
    for i in range(1, No1 +1):
        print(i, end = " ")

def Main():
    Value = int(input("Enter a number : "))   
    PrintAscendingNumbers(Value)

if __name__ == "__main__":
    Main() 