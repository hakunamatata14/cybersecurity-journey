import base64
import json
import getpass

token = getpass.getpass("Enter JWT locally: ")

parts = token.split(".")

if len(parts) != 3:
    print("Invalid JWT format")
    raise SystemExit

def decode(part):
    part += "=" * (-len(part) % 4)
    return json.loads(base64.urlsafe_b64decode(part))

header = decode(parts[0])
payload = decode(parts[1])

print("\nJWT Header:")
print(json.dumps(header, indent=2))

print("\nJWT Payload field names:")
print(list(payload.keys()))

data = payload.get("data", {})
print("\nUser claim field names:")
print(list(data.keys()))

print("\nSecurity checks:")
print("Password field present:", "password" in data)
print("Expiry field present:", "exp" in payload)
