def Binary(no):
    iBinary = ""

    while no > 0:
        iDigit = no % 2
        iBinary = str(iDigit) + iBinary
        no = no // 2

    return iBinary

def main():
    iRet = 0
    no = int(input("Enter Number: "))
    iRet = Binary(no)
    print("Binary Equivalent:", iRet)

if __name__ == "__main__":
    main()