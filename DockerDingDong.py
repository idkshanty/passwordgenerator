import secrets
import string
import pyperclip

def generate_password(length=16):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(characters) for i in range(length))
    return password

print("=" * 40)
print("       PASSWORD GENERATOR")
print("=" * 40)

lengths = [8, 12, 16]

for length in lengths:
    pwd = generate_password(length)
    print(f"\n[{length} characters]")
    print(f"  {pwd}")

strong = generate_password(20)
print(f"\n[20 characters - copied to clipboard]")
print(f"  {strong}")

try:
    pyperclip.copy(strong)
    print("\n  Copied to clipboard successfully.")
except Exception:
    print("\n  (Clipboard not available in this environment)")

print("\n" + "=" * 40)