import hashlib

# RSA KEYS (same as Task 1)
p = 5
q = 11

n = p * q
phi = (p - 1) * (q - 1)

e = 3

d = 1
while (e * d) % phi != 1:
    d += 1

# HASH FUNCTION
def get_hash(message):
    return int(hashlib.sha256(message.encode()).hexdigest(), 16)

# SIGN
def sign(message):
    h = get_hash(message)
    return (h ** d) % n

# VERIFY
def verify(message, signature):
    h = get_hash(message)
    return (signature ** e) % n == (h % n)

# TEST
msg = "Hello"
sig = sign(msg)

print("Message:", msg)
print("Signature:", sig)
print("Valid:", verify(msg, sig))

# tampered message
print("After change:", verify("Hello!", sig))