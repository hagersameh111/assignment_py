def main_menu():
    while True:

     print("1-Add item ")
     print("2-remove items")
     print("3-update quantity")
     print("4-view cart")
     print("5-exit")

     choice =input("\n enter ur choice ").strip()
     
     if choice == "1":
        add_item()
     elif choice == "2":
        remove_item()  
     elif choice == "3":
        update_quantity() 
     elif choice == "4":
        view_cart()
     elif choice == "5":
        print("exiting...")
        break
     else:
        print("enter vali num")


cart= {}
def add_item():
   
   item = input("\nEnter item name: ").strip()
   try: 
       amount= int(input("Enter amount: ").strip())
       price= float(input("Enter the price: ").strip())
       cart[item]= {"amount": amount , "price":price}
       print(f"Item '{item}' added to cart with quantity {amount} and price {price}.")
       print(cart)
   except ValueError:
        print("Invalid input for quantity or price.")   
    
def remove_item():
    item = input("\nEnter item name: ").strip()
    if item in cart:
        del cart[item]
        print(f"Item '{item}' removed from cart.")
    else:
        print(f"Item '{item}' not found in cart.")

def  update_quantity():
    item = input("\nEnter item name: ").strip()
    if item in cart:
        try:
          new_amount= int(input("new amount: ").strip())
          cart[item]["amount"]= new_amount
          print(f"Quantity of '{item}' updated to {new_amount}.")
        except ValueError:
          print("Invalid input")
    else:
        print(f"Item '{item}' not found in cart.")

def  view_cart():
    sum=0
    print(f"{'item_name':20},{'amount':20},{'price':20},{'totalprice':20}")
    for item_name,data in cart.items():
        totalprice=data['amount']*data['price']
        print(f"{item_name:20},{data['amount']:20},{data['price']:20},{totalprice:20}")        
        sum += totalprice 
    print("-"*80)
    print(f"\nTotal amount in cart: {sum}")
main_menu()
       

