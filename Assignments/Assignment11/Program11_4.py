def Reverse(iNo):
    rev = 0
    digit = 0

    while(iNo > 0):
        digit = iNo % 10
        rev = (rev * 10) + digit
        iNo = int(iNo / 10)

    return rev

def main():
    iRet = 0
    iValue = int(input("Enter the number :"))

    iRet = Reverse(iValue)

    print("Reverse number is : ",iRet)

if __name__ == "__main__":
    main()