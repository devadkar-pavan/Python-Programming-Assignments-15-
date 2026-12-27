Minimum = lambda A, B : A if (A < B) else B

def main():
    No1 = 50
    No2 = 30

    print("First number : ", No1)
    print("Second number : ", No2)

    Ret = Minimum(No1, No2)

    print("Minimum number : ", Ret)

if __name__ == "__main__":
    main()