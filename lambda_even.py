CheckEven = lambda No : (No % 2 == 0)

def main():
    Value = 10

    print("Input number : ", Value)

    Ret = CheckEven(Value)

    print("Is number even : ", Ret)

if __name__ == "__main__":
    main()