def number_pyramid(rows):
    for i in range(1, rows + 1):

        print(" " * (rows - i), end="")

        # Print numbers
        for j in range(1, i + 1):
            print(j, end=" ")

        print()

try:
    n = int(input("Enter number of rows for the pyramid: "))
    print("\nGenerated Number Pyramid:\n")
    number_pyramid(n)
except ValueError:
    print("⚠ Please enter a valid integer.")