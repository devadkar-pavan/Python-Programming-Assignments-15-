CheckOdd = lambda No : (No % 2 != 0)

def main():
    Value = 7

    print("Input number : ", Value)

    Ret = CheckOdd(Value)

    print("Is number odd : ", Ret)

if __name__ == "__main__":
    main()