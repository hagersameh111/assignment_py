def main_menu():
    while True:
        print("\n1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Celsius to Kelvin")
        print("4. Kelvin0 to Celsius")

        choice = input("\nChoose conversion (1-4): ").strip()

        if choice == "1":
            cel_far()
            break
        elif choice == "2":
            far_cel()
            break
        elif choice == "3":
            cel_kel()
            break
        elif choice == "4":
            kel_cel()
            break   
        else:
            print("Incorrect input")
            continue

def validate_input():
     while True:
        try:
            return float(input("Enter temperature: "))
        except ValueError:
            print("Incorrect input")


def cel_far():
    """Converts Celsius to Fahrenheit"""
    temp = validate_input()

    f = temp * 9/5 + 32
    print(f"{temp}°C converted to {f}°F")
    

def far_cel():
    """Converts Fahrenheit to Celsius"""
    temp = validate_input()
    c = (temp - 32) * 5/9
    print(f"{temp}°F converted to {c}°C")


def cel_kel():   
    """Converts Celsius to Kelvin"""
    temp = validate_input()
    k = temp + 273.15
    print(f"{temp}°C converted to {k}K")


def kel_cel():
    """Converts Kelvin to Celsius"""
    temp = validate_input()
    c = temp - 273.15
    print(f"{temp}K converted to {c}°C")





main_menu()
