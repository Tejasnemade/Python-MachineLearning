# Q4. Write a program which accepts one number and prints reverse of that number 
# Input: 123
# Output: 321


def Reverse(No1):
    Ans = 0
    for i in range(len(str(No1))):
        Result = No1 % 10
        Ans = Ans * 10 + Result 
        No1 = No1 // 10
    print(Ans)    


def Main():
    Value = int(input("Enter a number : "))
    Reverse(Value)

if __name__ == "__main__":
    Main() 