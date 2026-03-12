try:
    numerator = int(input("Enter the numerator: "))
    denominator = int(input("Enter the denominator: "))

    result = numerator / denominator

except ZeroDivisionError:
    print("Error: Denominator cannot be zero.")

except ValueError:
    print("Error: Please enter valid integers.")

else:
    print("The result is:", result)

finally:
    print("Operation completed.")