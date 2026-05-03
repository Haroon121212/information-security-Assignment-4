# Step 1: Choose small prime numbers
p = 5
q = 11
# Step 2: Calculate n and phi
n = p * q
phi = (p - 1) * (q - 1)
# Step 3: Choose public key e
e = 3
# Step 4: Find private key d
d = 1
while (e * d) % phi != 1:
    d += 1
print("Public Key (e, n):", (e, n))
print("Private Key (d, n):", (d, n))
# ENCRYPT FUNCTION
def encrypt(message):
    encrypted = []
    for ch in message:
        m = ord(ch)
        c = (m ** e) % n
        encrypted.append(c)
    return encrypted
# DECRYPT FUNCTION
def decrypt(cipher):
    decrypted = ""
    for c in cipher:
        m = (c ** d) % n
        decrypted += chr(m)
    return decrypted
# TEST
msg = "Ali"
print("Original:", msg)
cipher = encrypt(msg)
print("Encrypted:", cipher)
plain = decrypt(cipher)
print("Decrypted:", plain)