# Q2. Write a program which accepts one number and prints its factors.
# Input: 12
# Output: 1 2 3 4 6 12


def PrintFactors(No1):
    for i in range(1, No1 + 1):
        if No1 % i == 0:
            print(i, end=" ")   

def Main():
    Value = int(input("Enter a number : "))    
    PrintFactors(Value)

if __name__ == "__main__":
    Main() 