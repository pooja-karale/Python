
def SumDigit(iNo):
    iSum = 0
    Digit = 0

    while(iNo > 0):
        Digit = iNo % 10
        iSum = iSum + Digit
        iNo = int(iNo / 10)

    return iSum
    
def main():
    iRet = 0
    iValue = int(input("Enter the number :"))

    iRet = SumDigit(iValue)

    print("Summation of Digits  is : ",iRet)

if __name__ == "__main__":
    main()