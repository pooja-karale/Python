ChkOdd = lambda iNo : (iNo % 2 == 1)

def main():
    Data = [1,2,3,4,5,6,7,8]

    print("Elements are :",Data)

    MData = list(filter(ChkOdd,Data))
    print("Odd numbers : ",MData)
    
if __name__ == "__main__":
    main()