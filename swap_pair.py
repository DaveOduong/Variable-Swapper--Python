def swap_pair(a, b):
    a, b = b, a  # tuple packing & unpacking
    return a, b


if __name__ == "__main__":
    a = input("Enter first value (a): ")
    b = input("Enter second value (b): ")
    x, y = swap_pair(a, b)
    print(f"After swap: x={x}, y={y}")
