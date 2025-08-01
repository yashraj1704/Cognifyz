def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def main():
    print(" Temperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Choose conversion type (1 or 2): ")

    try:
        temp = float(input("Enter temperature value: "))

        if choice == '1':
            result = celsius_to_fahrenheit(temp)
            print(f"{temp}°C = {result:.2f}°F")
        elif choice == '2':
            result = fahrenheit_to_celsius(temp)
            print(f"{temp}°F = {result:.2f}°C")
        else:
            print(" Invalid choice. Please enter 1 or 2.")

    except ValueError:
        print(" Please enter a valid number.")

if __name__ == "__main__":
    main()