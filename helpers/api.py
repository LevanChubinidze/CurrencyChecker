import requests
import sys

def request_data():
    url = "https://nbg.gov.ge/gw/api/ct/monetarypolicy/currencies"
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.HTTPError as e:
        sys.exit(f"\n❌ {e}\n")

    return response.json()
