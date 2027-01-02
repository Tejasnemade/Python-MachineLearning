# Q7. Write a program which contains one function that accept one number from user and returns true if number is divisible by 5 
# otherwise return false.
# Input : 8     Output : False
# Input : 25    Output : True

def IsDivisibleByFive(No):
    return No % 5 == 0

def Main():
    Value = int(input("Enter a number : "))
    Result = IsDivisibleByFive(Value)
    print(Result)

if __name__ == "__main__":
    Main()    