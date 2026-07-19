#GroceryStoreBillingSystem 
# Dictionaries 
products = {
    "Rice": 60,
    "Milk": 30,
    "Sugar": 45,
    "curd":10, 
    };

def bill():
    item = input("Enter product: ")
    qty = int(input("Enter quantity: "))

    if item in products:
        total = products[item] * qty

        if total >= 500:
            discount = total * 0.10
        else:
            discount = 0

        final = total - discount

        print("\n----- Bill -----")
        print("Product:", item)
        print("Quantity:", qty)
        print("Total:", total)
        print("Discount:", discount)
        print("Final Bill:", final)
    else:
        print("Product not available.")

bill()