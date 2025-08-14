def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

try:
    price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount percentage: "))

    if not (0 <= discount_percent <= 100):
        print("Error: Discount percentage must be between 0 and 100.")
    else:
        final_price = calculate_discount(price, discount_percent)

        if discount_percent >= 20:
            print(f"Final price after discount: {final_price}")
        else:
            print(f"No discount applied. Final price: {final_price}")

except ValueError:
    print("Error: Please enter valid values.")
