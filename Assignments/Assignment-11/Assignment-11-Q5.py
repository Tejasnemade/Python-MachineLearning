# Q5. Write a program which accepts one number and checks whether it is palindrome or not.
# Input: 121
# Output: Palindorme

def CheckPalindorme(No1):
    Temp = No1
    Ans = 0
    for i in range(len(str(No1))):
        Result = Temp % 10
        Ans = Ans * 10 + Result 
        Temp = Temp // 10
    if No1 == Ans:
        print("Palindorme")
    else:
        print("Not Palindorme")        


def Main():
    Value = int(input("Enter a number : "))
    CheckPalindorme(Value)

if __name__ == "__main__":
    Main()