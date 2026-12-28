Divisible = lambda iNo : (iNo % 5 == 0)

def main():
    iRet = 0
    iValue = int(input("Enter number :"))

    iRet = Divisible(iValue)

    if(iRet == True):
        print("Number is Divisible by 5")

    else:
        print("Number is not Divisible by 5")

if __name__ == "__main__":
    main()