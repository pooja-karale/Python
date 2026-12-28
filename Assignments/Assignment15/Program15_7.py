String = lambda sValue : (len(sValue) > 5)

def main():
    Result = 0
    Data = ["Pooja", "Namrata", "Marvellous", "Python", "Programming"]

    Result = list(filter(String,Data))
    print("String size is greater than 5 are : ",Result)



if __name__ == "__main__":
    main()
