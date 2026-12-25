# Q5. Write a program which accepts one number and prints that many numbers in reverse order.
# Input: 5
# Output: 5 4 3 2 1

def PrintDescendingNumbers(No1):
    for i in range(No1, 0 ,-1):
        print(i, end = " ")

def Main():
    Value = int(input("Enter a number : "))   
    PrintDescendingNumbers(Value)

if __name__ == "__main__":
    Main() 