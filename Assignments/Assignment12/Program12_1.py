def  Vowel(ch):
    if ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u" or ch== "A" or ch == "E" or ch == "I" or ch == "O" or ch =="U":
        return True
    else:
        return False
    
def main():
    bRet = False

    Char = input("Enter Character : ")
    bRet = Vowel(Char)

    if(bRet == True):
        print("It is Vowel")

    else:
        print("It is not vowel")

if __name__ == "__main__":
    main()