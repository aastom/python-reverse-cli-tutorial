
import sys

def reverse_string(s):
    """Reverses a given string."""
    return s[::-1]

def main():
    """
    Main function for the CLI script.
    It expects one command-line argument: the string to be reversed.
    """
    if len(sys.argv) < 2:
        print("Usage: python reverse.py <string_to_reverse>")
        sys.exit(1)

    input_string = sys.argv[1]
    reversed_string = reverse_string(input_string)
    print(f"Original: {input_string}")
    print(f"Reversed: {reversed_string}")

if __name__ == "__main__":
    main()
