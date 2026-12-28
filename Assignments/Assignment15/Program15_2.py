ChkEven = lambda iNo : (iNo % 2 == 0)

def main():
    Data = [1,2,3,4,5,6,7,8]

    print("Elements are :",Data)

    MData = list(filter(ChkEven,Data))
    print("Even numbers : ",MData)

if __name__ == "__main__":
    main()