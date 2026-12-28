Maximum = lambda iNo1, iNo2 : iNo1 > iNo2

def main():
    iRet = 0
    iValue1 = int(input("Enter first number :"))
    iValue2 = int(input("Enter second number :"))

    iRet = Maximum(iValue1, iValue2)

    if(iRet == True):
        print(iValue1,"is Maximum")

    else:
        print(iValue2,"is Maximum")
    
if __name__ == "__main__":
    main()