# Q10. Write a program which accept name from user and display length of its name.
# Input : Marvellous        Output : 10

def LengthOfString(Text):
    length = 0
    for i in Text:
        length = length + 1
    print(length)

def Main():
    Value = input("Enter a name : ")
    LengthOfString(Value)

if __name__ == "__main__":
    Main() 