import sys
import requests
import json

if len(sys.argv)!=2:
    print("Missing command-line arguement")
    sys.exit(1)

if len(sys.argv)==2:
    try:
        value=float(sys.argv[1])
        response=requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=4ea05562352f3265983c8bf1fc6e6c5fb9e2e48af3116f4916a0297f54c1110f")
        o = response.json()
        bit_price=float(o["data"]["priceUsd"])
        amount=value*bit_price
        print(f"${amount:,.4f}")
    except ValueError:
        print("Command-line arguement is not a number")
        sys.exit(1)





#print(json.dumps(response.json(),indent=2))

