# def min_max(num1, num2, num3):
#     smallest = min(num1, num2, num3)
#     largest = max(num1, num2, num3)
#     middle = sum([num1, num2, num3]) - smallest - largest
#     return smallest, middle, largest

# lowest, middle, highest = min_max(5, 2, 8)
# print(f"Lowest: {lowest}, Middle: {middle}, Highest: {highest}")

# def power(base, exponent=2, test=1):
#     return base ** exponent + test

# print(power(3))  # Output: 10
# print(power(2, 3, 4))  # Output: 12

# def test2(num1, num2, str2):
#     result1 = num1 * num2
#     print(f'blablabla {result1}, {str2}')

# test2(3, 4, 'hello')  # Output: blablabla 12, hello

def make_order(item, quantity, price):
    total_cost = quantity * price
    return f"Order: {quantity} x {item} at ${price} each. Total cost: ${total_cost}"