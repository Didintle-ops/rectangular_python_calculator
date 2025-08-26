# input_handler.py

def get_float_input(prompt):
    """Prompts the user and returns a float."""
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Please enter a valid number.")
