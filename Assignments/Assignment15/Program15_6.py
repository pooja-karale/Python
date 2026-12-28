from functools import reduce

Manimum  = lambda iNo1,iNo2  : iNo1 if iNo1 < iNo2 else iNo2

def main():
    Data = [9,2,6,4,5]

    RData = reduce(Manimum,Data)
    print("Manimum from all elements is  : ",RData)


if __name__ == "__main__":
    main()