# verify_otp.py
from totp_utils import verify_totp
import sys

try:
    hex_seed = open("data/seed.txt").read().strip()
except Exception:
    print("seed not found")
    sys.exit(1)

code = input("Enter 6-digit code to verify: ").strip()
valid = verify_totp(hex_seed, code)
print("valid:", valid)
