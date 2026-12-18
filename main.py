import statistics

data = [3, 4, 6, 8, 12, 7, 8, 13, 15]

while True:
    print("\n1. Mean\n2. Mode\n3. Median\n4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        print("Mean =", statistics.mean(data))
    elif choice == "2":
        print("Mode =", statistics.mode(data))
    elif choice == "3":
        print("Median =", statistics.median(data))
    elif choice == "4":
        break
    else:
        print("Invalid Choice")
