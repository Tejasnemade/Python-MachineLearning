# Q1. Write a program which accepts one character and checks whether it is vowel or consonant
# Input: a
# Output: Vowel

def CheckVowel(Character):
    Ans = Character.lower()
    if Ans in "aeiou":
        print("Vowel")
    else:
        print("Consonant")        


def Main():
    Value = input("Enter a character : ")
    CheckVowel(Value)

if __name__ == "__main__":
    Main()