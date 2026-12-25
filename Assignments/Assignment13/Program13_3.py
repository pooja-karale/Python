def Perfect(no):
    iSum = 0
    i = 1

    while i <= no //2:
        if no % i == 0:
            iSum = iSum + i
        i = i + 1

    if iSum == no:
        return True
    else:
        return False

def main():
    no = int(input("Enter Number: "))

    bRet = Perfect(no)

    if bRet == True:
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__ == "__main__":
    main()