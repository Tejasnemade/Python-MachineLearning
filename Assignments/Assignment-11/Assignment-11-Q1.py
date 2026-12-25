# Q1. Write a program which accepts one number and checks whether it is prime or not.
# Input: 11
# Output: Prime Number 

def Prime(No1):
    for i in range(2, No1):
        if No1 % i == 0:
            print("Not Prime number")
            return

    print("Prime Number")

def Main():
    Value = int(input("Enter a number : "))    
    Prime(Value)

if __name__ == "__main__":
    Main() 