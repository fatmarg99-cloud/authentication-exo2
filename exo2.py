import hashlib
import secrets
import hmac

# Create a fictitious user account
username = "student"
password = "123456"

# Generate a random salt
salt = secrets.token_bytes(16)

# Derive password hash
password_hash = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode(),
    salt,
    600000
)

# Store only salt and password hash
stored_salt = salt
stored_hash = password_hash

# Verification function
def verify_password(input_password):
    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        input_password.encode(),
        stored_salt,
        600000
    )

    return hmac.compare_digest(new_hash, stored_hash)


# Test authentication
print("=== Part A: Password Authentication ===")

print("Correct password:", verify_password("123456"))
print("Incorrect password:", verify_password("wrong123"))


import secrets

# Generate a six-digit OTP
otp = str(secrets.randbelow(900000) + 100000)

print("=== Part B: OTP Simulation ===")
print("Your verification code is:", otp)

attempts = 0
max_attempts = 3
used = False
verified = False

# Verify OTP
while attempts < max_attempts:

    entered_code = input("Enter your OTP: ")

    attempts += 1

    if used:
        print("OTP already used!")
        break

    if entered_code == otp:
        print("OTP verified successfully!")
        used = True
        verified = True
        break
    else:
        print("Incorrect OTP!")

if not verified and attempts == max_attempts:
    print("Maximum attempts reached. Access denied.")

# Test second use
if verified:
    print("\nTesting OTP reuse:")
    if used:
        print("OTP already used! Access denied.")


import hashlib
import secrets
import hmac

# Create a fictitious user account
password = "123456"
salt = secrets.token_bytes(16)

stored_hash = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode(),
    salt,
    600000
)

# Password verification
def verify_password(input_password):
    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        input_password.encode(),
        salt,
        600000
    )

    return hmac.compare_digest(new_hash, stored_hash)


# MFA verification
def authenticate(input_password, entered_otp, otp):
    password_ok = verify_password(input_password)
    otp_ok = (entered_otp == otp)

    if password_ok and otp_ok:
        print("Access granted! Authentication successful.")
    else:
        print("Access denied! Authentication failed.")


# Generate OTP
otp = str(secrets.randbelow(900000) + 100000)

print("=== Part C: MFA Simulation ===")
print("Generated OTP:", otp)

# Test 1: Correct password and correct OTP
print("\nTest 1: Correct password and correct OTP")
authenticate("123456", otp, otp)

# Test 2: Correct password and incorrect OTP
print("\nTest 2: Correct password and incorrect OTP")
authenticate("123456", "000000", otp)

# Test 3: Incorrect password and correct OTP
print("\nTest 3: Incorrect password and correct OTP")
authenticate("wrong123", otp, otp)