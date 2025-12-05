# generate_otp.py
import time
from totp_utils import generate_totp

# Load decrypted seed
try:
    with open("data/seed.txt", "r") as f:
        hex_seed = f.read().strip()
except FileNotFoundError:
    print("seed not found")
    exit(1)

# Generate TOTP
code = generate_totp(hex_seed)

# Time remaining in current 30-sec window
valid_for = 30 - (int(time.time()) % 30)

print(code)
print("valid_for:", valid_for)
