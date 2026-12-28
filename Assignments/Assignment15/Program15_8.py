Divisible = lambda iNo : ((iNo % 3 == 0) and (iNo % 5 == 0))

def main():
    Data = [15,21,51,35,27,30,13,3]

    FData = list(filter(Divisible,Data))
    print("Number Divisible by 3 and 5 : ",FData)
    
if __name__ == "__main__":
    main()