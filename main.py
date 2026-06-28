def decimal_to_binary(n):
    # Handle the edge case for zero
    if n == 0:
        return "0"
    
    binary_digits = []
    while n > 0:
        remainder = n % 2
        binary_digits.append(str(remainder))
        n = n // 2  # Integer division to get the next quotient
    
    # The digits are collected in reverse order, so we reverse them back
    binary_digits.reverse()
    
    return "".join(binary_digits)

# --- Example Usage ---
decimal_num = 29
binary_num = decimal_to_binary(decimal_num)

print(f"The binary representation of {decimal_num} is: {binary_num}")
# Built-in alternative check
print(f"Verification using Python's built-in bin(): {bin(decimal_num)[2:]}")