cart = []
price = input("Enter the price of the item or 'q' to quit: ")

while price != 'q':
    try:
        price = float(price)

        if price < 0:
            raise ValueError("Price cannot be negative.")

        cart.append(price)
        print("Price added to cart. Current cart:", cart)

    except ValueError as e:
        print("Error:", e)

    finally:
        print("Number of items:", len(cart))
        print("Total:", sum(cart))

    price = input("Enter the price of the item or 'q' to quit: ")
    
    
