def Divisible(iNo):
    if iNo % 3 and iNo % 5 == 0:
        return True
    else:
        return False
        
def main():
    iValue = int(input("Enter the number : ")) 
    
    bRet = Divisible(iValue)

    if(bRet == True):
        print("Number is Divisible by 3 and 5")

    else:
        print("Number is not Divisible by 3 and 5")

if __name__ == "__main__":
    main()