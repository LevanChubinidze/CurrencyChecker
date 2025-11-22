from helpers.api import request_data
from helpers.input_utils import validate_code
from helpers.formatter import display_currency
from helpers.logger import save_history

def get_data():
    """
    Function required by CS50 for testing
    Fetches currensy API data and returns JSON.
    """
    return request_data()

def validate_input():
    """
    Required by CS50 for test coverage.
    For validatong a 3-letters currency code input.
    """
    return validate_code()

def find_currency(coins, code):
    """
    Finds currency data for a specific currency code.
    Returns the currency dictionary if found, otherwise None.
    """
    for coin in coins[0]["currencies"]:
        if coin["code"] == code:
            return coin
    return None

def main():

    """
    Main function to execute the currency lookup program.
    """

    #Main function starts with a welcome message.
    print("\n--------------------------------------------",
          "\n    Welcome to the Currency Checker!",
          "\n--------------------------------------------")

    # Fetch currency data
    coins = get_data()

    while True: # Prompt user for currency code
        code = validate_input()
        coin = find_currency(coins, code)
        if coin:
            # Display currency information
            display_currency(coin)
            # Log the successful lookup
            save_history(code)
        else:
            print("\n❌ Currency code not found.")

        # Ask user if they want to check another currency
        again = input("\nDo you want to check another currency? (yes/no): ").lower()
        if again not in ("yes", "y"):
            print(f"\n  🔚  Exiting the program. Goodbye!  🔚",
                  "\n------------------------------------------\n")
            break

if __name__ == "__main__":
    main()
