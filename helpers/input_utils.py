def validate_code():
    """
    Prompts the user to input a 3-letter currency code and validates it.
    Returns the valid currency code in uppercase.
    """
    while True:
        code = input("\nEnter a 3-letter currency code (e.g., USD, EUR, CHF): ").strip().upper()
        if len(code) == 3 and code.isalpha():
            return code
        else:
            print("\n❌ Invalid input. Please enter a valid 3-letter currency code.")
