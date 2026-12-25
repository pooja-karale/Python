def CountDigit(iNo):
    Count = 0

    while(iNo > 0):
        iNo % 10
        Count = Count + 1
        iNo = int(iNo / 10)

    return Count
   
def main():
    iRet = 0
    iValue = int(input("Enter the number :"))

    iRet = CountDigit(iValue)

    print("Count of digits:", iRet)


if __name__ == "__main__":
    main()