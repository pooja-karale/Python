def Factors(iNo):
    for i in range(2, iNo // 2):
        if iNo % i == 0:
            print(i)

    
    
def main():
    iValue = int(input("Enter Number: "))

    print("Factors are:")
    Factors(iValue)
  
if __name__ == "__main__":
    main()