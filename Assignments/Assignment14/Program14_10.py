Largest = lambda iNo1, iNo2, iNo3: iNo1 if (iNo1 > iNo2 and iNo1 > iNo3) else (iNo2 if iNo2 > iNo3 else iNo3)


def main():
    Result = 0
    iValue1 = int(input("Enter first number : "))
    iValue2 = int(input("Enter second number : "))
    iValue3 = int(input("Enter third number : "))

    Result = Largest(iValue1, iValue2, iValue3)

    print("Largest number is : ", Result)


if __name__ == "__main__":
    main()