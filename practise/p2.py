def main_menu():
    while True:
        print("1. Find the sum and average")
        print("2. Find the maximum and minimum")
        print("3. Remove duplicates")
        print("4. Sort in ascending and descending order")
        print("5. Filter even and odd numbers")

        choice= input("\nEnter ur choice: ").strip()

        if choice == "1":
            sum_avrg()
        elif choice == "2":
            max_min()
        elif choice == "3":
            remove_duplicates()
        elif choice == "4":
            sort_list()
        elif choice == "5":
            even_odd()    
        else:
            print("invalid input")


def handle_list():
        """input list handling """
        usr_list= input("\nEnter ur list sepretaded by space: ").split()
        try :
            numbers =[float(x) for x in usr_list]
            return  numbers
        except ValueError:
                print("invalid inputs")
        
        return []




def sum_avrg():
    """Calculate sum and average of a list"""
    numbers = handle_list()
    total= sum(numbers)
    average = total /len(numbers) if numbers else 0

    print(f"\nSum: {total}")
    print(f"Average: {average}")



def max_min():
    """Finds maximum and minimum in a list"""
    numbers = handle_list()
    num_max = max(numbers)
    num_min = min(numbers)
    print(f"\nMaximum: {num_max}")
    print(f"minimum: {num_min}")


def remove_duplicates():
      """prin5t list without duplicates"""
      numbers=handle_list()
      no_duplicate= set(numbers)
      print(f"\nList without duplicates: {no_duplicate}")


def sort_list():
     """prints sorted list in asc order """
     numbers=handle_list()
     sorted_list=sorted(numbers)
     print(f"\nSorted list {sorted_list}")


def even_odd():
    """print even numbers"""
    numbers=handle_list()
    even_numbers = [num for num in numbers if num % 2 == 0]
    odd_numbers = [num for num in numbers if num % 2 != 0]
    print("Even numbers:", even_numbers)
    print("Odd numbers:", odd_numbers)

main_menu()
     



