def Addition(iNo1,iNo2):
    return iNo1 + iNo2

def Subtraction(iNo1,iNo2):
    return iNo1 - iNo2


def Multiplication(iNo1,iNo2):
    return iNo1 * iNo2

def Division(iNo1,iNo2):
    return iNo1 / iNo2
    
def main():

    iValue1 = int(input("Enter first Number: "))
    iValue2 = int(input("Enter second Number: "))

    print("Addition is : ",Addition(iValue1,iValue2))
    print("Subtraction is : ",Subtraction(iValue1,iValue2))
    print("Multiplication is : ",Multiplication(iValue1,iValue2))

    if iValue2 != 0:
        print("Division is : ",Division(iValue1,iValue2))

    else:
        print("Division is not possible")


if __name__ == "__main__":
    main()