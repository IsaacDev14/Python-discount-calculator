# Python Discount Calculator

A simple Python program that calculates the final price of an item after applying a discount.  
If the discount is **20% or higher**, it is applied to the original price. Otherwise, the original price is returned without changes.

## Features
- Takes **original price** and **discount percentage** as input.
- Validates that the discount percentage is between 0% and 100%.
- Applies the discount only if it is **20% or higher**.
- Returns the final price after discount or the original price if no discount is applied.

## How It Works
1. The program prompts the user to enter:
   - The original price of the item.
   - The discount percentage.
2. It checks:
   - If the discount is valid (0–100%).
   - If the discount is at least 20%.
3. It prints:
   - The discounted price (if discount ≥ 20%).
   - The original price with a message if discount < 20%.

## Example Run
Enter the original price: 1000
Enter the discount percentage: 25
Final price after discount: 750.0

## Requirements
- Python 3.x

## How to Run
1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run:
   ```bash
   python3 main.py

## License
This project is licensed under the MIT License.

