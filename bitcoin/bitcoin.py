import requests
import sys

API_KEY = "23efea7730f8be69d0d9a400259691dcc62b653659823a321e35eff6a5f1bb6e"

try:
    headers = {"Authorization": f"Bearer {API_KEY}"}
    r = requests.get("https://rest.coincap.io/v3/assets/bitcoin", headers=headers)
    content = r.json()
    price = float(content.get("data", {}).get("priceUsd"))
except requests.RequestException:
    sys.exit
except (KeyError, ValueError):
    sys.exit

try:
    n = sys.argv[1]
except IndexError:
    sys.exit("missing command line")

try:
    n = float(n)
except ValueError:
    sys.exit("Command-line argument is not a number")

print(f"${n * price:,.4f}")
