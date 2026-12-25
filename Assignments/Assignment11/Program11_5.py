def Reverse(iNo):
    rev = 0
    digit = 0
    temp = iNo

    while(iNo > 0):
        digit = iNo % 10
        rev = (rev * 10) + digit
        iNo = int(iNo / 10)

    if temp == rev:
        return True

    else:
        return False


def main():
    iRet = 0
    iValue = int(input("Enter the number :"))

    iRet = Reverse(iValue)

    if(iRet == True):
        print("Number is palindrome")
    else:
        print("Number is not palindrome")
       

if __name__ == "__main__":
    main()