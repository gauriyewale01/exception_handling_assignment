prices=[120, 350, "abc", 500, -200, 800]
total=0
for price in prices:
    try:
        if not isinstance(price, (int, float)):
            raise TypeError("Not a number")
        
        if price < 0:
            raise ValueError("Negative price not allowed")
        
        total += price
        print("Running total: ", total)

    except TypeError:
        print("Invalid item skipped: ", price)

    except ValueError as e:
        print(e, "-", price)

print("Final total: ", total)            