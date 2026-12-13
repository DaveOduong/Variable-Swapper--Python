# Variable Swapper (Python)

A simple Python program that swaps the values of two variables using tuple packing and unpacking.

## How It Works

1. Prompts the user to enter two values (`a` and `b`).
2. Passes both values to the `swap_pair()` function.
3. Uses tuple unpacking to exchange their values without a temporary variable.
4. Returns the swapped values.
5. Displays the results.

## How Swapping Works

Python allows multiple assignment to swap variables in a single statement:

```python
a, b = b, a
```

The original values are exchanged without requiring a temporary variable.

## Usage

Run the script:

```bash
python swap_pair.py
```

## Example Output

```text
Enter first value (a): Hello
Enter second value (b): World
After swap: x=World, y=Hello
```

## Technical Details

- **Language:** Python 3
- **Function:** `swap_pair(a, b)`
- **Technique:** Tuple packing and unpacking.
- **Input:** Two strings.
- **Return type:** Tuple.
- **Temporary variable:** Not required.
- **Time complexity:** O(1)
- **Space complexity:** O(1)
