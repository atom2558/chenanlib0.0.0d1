def read_int(prompt: str = "") -> int:
    """Prompt until an integer is entered. EOF and interrupts propagate."""
    while True:
        line = input(prompt)
        try:
            return int(line)
        except ValueError:
            print("Please enter an integer.")
