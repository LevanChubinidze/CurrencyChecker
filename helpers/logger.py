from datetime import datetime
import getpass

def save_history(code):
    """
    Saves the currency lookup history to a log file.
    Each entry includes the currency code, Username and the timestamp of the lookup.
    """
    with open("history.txt", "a") as file:
        username = getpass.getuser()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"Currency: {code} | Username: {username} | Date: {timestamp}\n")
