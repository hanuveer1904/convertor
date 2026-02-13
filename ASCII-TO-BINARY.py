def binary_to_ascii(binary_str):
    # Split binary string into chunks of 8 bits
    binary_values = binary_str.split()
    ascii_text = ''.join([chr(int(b, 2)) for b in binary_values])
    return ascii_text

# Example usage
binary_input = input('Enter the text in binary:   ')  # "Hello"
ascii_output = binary_to_ascii(binary_input)
print("ASCII Output:", ascii_output)
