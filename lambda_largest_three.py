Maximum = lambda A, B, C : A if (A > B and A > C) else (B if (B > C) else C)

def main():
    No1 = 10
    No2 = 20
    No3 = 30

    print("First number : ", No1)
    print("Second number : ", No2)
    print("Third number : ", No3)

    Ret = Maximum(No1, No2, No3)

    print("Largest number : ", Ret)

if __name__ == "__main__":
    main()