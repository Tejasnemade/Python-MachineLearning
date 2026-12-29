# Q7. Write a lambda function which accepts one number and returns True if divisible by 5.

CheckDivisibleByFive = lambda No1 : No1 % 5 == 0

def Main():
    Value = int(input("Enter a number : ")) 

    Result = CheckDivisibleByFive(Value)
    
    print(Result)

if __name__ == "__main__":
    Main()