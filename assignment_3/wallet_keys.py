"""
Assignment 3: RSA Public/Private Keys and Simple Digital Wallet
----------------------------------------------------------------
This file implements RSA manually using math operations only.

What is implemented manually:
1. Prime number generation
2. gcd calculation
3. Extended Euclidean Algorithm
4. Modular inverse calculation
5. RSA key pair generation
6. Encrypt/Decrypt demonstration

Important:
- This is for education only.
- Real wallets use elliptic curve cryptography and secure standards.
"""

import hashlib
import random


def gcd(a, b):
    """Compute greatest common divisor using Euclid's algorithm."""
    while b != 0:
        a, b = b, a % b
    return a


def extended_gcd(a, b):
    """Return (g, x, y) such that ax + by = g = gcd(a, b)."""
    if b == 0:
        return a, 1, 0
    g, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return g, x, y


def modular_inverse(e, phi):
    """Find d such that (d * e) % phi == 1."""
    g, x, _ = extended_gcd(e, phi)
    if g != 1:
        raise ValueError("Modular inverse does not exist")
    return x % phi


def is_probable_prime(n, rounds=8):
    """Miller-Rabin primality test implemented manually."""
    if n < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    if n in small_primes:
        return True
    if n % 2 == 0:
        return False
    for p in small_primes:
        if n % p == 0:
            return False

    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2

    for _ in range(rounds):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        witness_found = True
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                witness_found = False
                break
        if witness_found:
            return False
    return True


def generate_prime(bits=16):
    """Generate an odd prime with a given bit size."""
    while True:
        candidate = random.getrandbits(bits)
        candidate |= (1 << (bits - 1))
        candidate |= 1
        if is_probable_prime(candidate):
            return candidate


def generate_rsa_keypair(bits=16):
    """Generate RSA keys manually from two primes p and q."""
    p = generate_prime(bits)
    q = generate_prime(bits)
    while q == p:
        q = generate_prime(bits)

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 65537
    if gcd(e, phi) != 1:
        e = 3
        while gcd(e, phi) != 1:
            e += 2

    d = modular_inverse(e, phi)

    public_key = (e, n)
    private_key = (d, n)
    return public_key, private_key, p, q, phi


def rsa_encrypt_int(message_int, public_key):
    """Encrypt integer m with public key (e, n): c = m^e mod n."""
    e, n = public_key
    if message_int >= n:
        raise ValueError("Message is too large for this key size")
    return pow(message_int, e, n)


def rsa_decrypt_int(cipher_int, private_key):
    """Decrypt integer c with private key (d, n): m = c^d mod n."""
    d, n = private_key
    return pow(cipher_int, d, n)


class RSAWallet:
    def __init__(self, owner_name, bits=16):
        self.owner_name = owner_name
        self.public_key, self.private_key, self.p, self.q, self.phi = generate_rsa_keypair(bits)
        self.address = self.generate_address()

    def generate_address(self):
        """Create a short wallet address from RSA public key hash."""
        e, n = self.public_key
        data = f"{self.owner_name}:{e}:{n}"
        return "0x" + hashlib.sha256(data.encode()).hexdigest()[:40]

    def show(self):
        e, n = self.public_key
        d, _ = self.private_key
        print("-" * 70)
        print(f"Owner        : {self.owner_name}")
        print(f"Prime p      : {self.p}")
        print(f"Prime q      : {self.q}")
        print(f"n = p*q      : {n}")
        print(f"phi(n)       : {self.phi}")
        print(f"Public Key   : (e={e}, n={n})")
        print(f"Private Key  : (d={d}, n={n})")
        print(f"Address      : {self.address}")


if __name__ == "__main__":
    # Create two wallets with manual RSA key generation.
    alice_wallet = RSAWallet("Alice", bits=16)
    bob_wallet = RSAWallet("Bob", bits=16)

    alice_wallet.show()
    bob_wallet.show()

    # Demo: Alice encrypts a small number using Bob's public key.
    message = 123
    cipher = rsa_encrypt_int(message, bob_wallet.public_key)
    recovered = rsa_decrypt_int(cipher, bob_wallet.private_key)

    print("\nRSA DEMO")
    print("-" * 70)
    print(f"Original message integer : {message}")
    print(f"Encrypted ciphertext     : {cipher}")
    print(f"Decrypted message        : {recovered}")
    print(f"Decryption correct?      : {message == recovered}")
