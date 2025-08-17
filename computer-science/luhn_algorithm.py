"""
Luhn algorithm implementation for validating numbers.

Steps
1. Take the digits of a number
2. Starting from the last digit (moving right to left), double every second digit
3. If the doubled number is greater than 9, add its digits
4. Add up all the digits
5. If the total is a multiple of 10, the number is valid
"""

def luhn_check(number: str) -> bool:
    """Check if a number is valid using the Luhn algorithm."""
    digits = [int(digit) for digit in number if digit.isdigit()]
    total = 0

    for index, digit in enumerate(reversed(digits)):
        if index % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit

    return total % 10 == 0

# Valid number: 79927398713
