"""
Helper script to generate credentials for .env file
Run this script to generate FLASK_SECRET_KEY and ADMIN_HASHED_PASSWORD
"""

import secrets
from flask_bcrypt import Bcrypt

print("=" * 60)
print("NMIMS Chatbot - Credential Generator")
print("=" * 60)
print()

# Generate Flask Secret Key
secret_key = secrets.token_hex(32)
print("1. FLASK_SECRET_KEY:")
print(f"   FLASK_SECRET_KEY={secret_key}")
print()

# Generate Admin Password Hash
bcrypt = Bcrypt()
print("2. ADMIN_HASHED_PASSWORD:")
print()
password = input("   Enter your desired admin password: ")
hashed = bcrypt.generate_password_hash(password).decode('utf-8')
print(f"   ADMIN_HASHED_PASSWORD={hashed}")
print()

# Test the hash
print("3. Verification (testing the hash):")
is_correct = bcrypt.check_password_hash(hashed, password)
print(f"   Password verification: {'✓ SUCCESS' if is_correct else '✗ FAILED'}")
print()

print("=" * 60)
print("Copy the above values to your .env file")
print("=" * 60)
