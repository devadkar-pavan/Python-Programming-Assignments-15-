CheckDivisible = lambda No : (No % 5 == 0)

def main():
    Value = 25

    print("Input number : ", Value)

    Ret = CheckDivisible(Value)

    print("Is number divisible by 5 : ", Ret)

if __name__ == "__main__":
    main()