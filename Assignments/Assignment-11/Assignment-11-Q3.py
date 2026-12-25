# Q3. Write a program which accepts one number and prints sum of digits.
# Input: 123
# Output: 6

def SumOfNumber(No1):
    Ans = 0
    for i in No1:
        Ans = Ans + int(i) 
    print(Ans)    


def Main():
    Value = input("Enter a number : ")
    SumOfNumber(Value)

if __name__ == "__main__":
    Main() 