# Q2. Write a program which accepts one number and prints sum of first N natural numbers.
# Input: 5
# Output: 15

def SumNatuaralNumbers(No1):
    Ans = 0
    for i in range(1, No1+1):
        Ans = Ans + i
    print(Ans)

def Main():
    Value = int(input("Enter a number : "))    
    SumNatuaralNumbers(Value)

if __name__ == "__main__":
    Main() 