# Q3. Write a program which accepts one number and checks whether it is perfect number or not.
# Input: 6
# Output: Perfect Number

def PerfectNumber(No):
    total = 0
    for i in range(1, No):
        if No % i == 0:
            total = total + i

    if total == No:
        print("Perfect number")
    else:
        print("Not a perfect number")

def Main():
    Value = int(input("Enter a number : "))  
    PerfectNumber(Value)

if __name__ == "__main__":
    Main() 