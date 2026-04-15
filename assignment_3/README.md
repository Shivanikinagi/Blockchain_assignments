# Assignment 3: Public/Private Keys and Digital Wallet Simulation

## 1. Objective
Create a basic wallet model to understand:
- Private key
- Public key
- Wallet address

## 2. Theory
### Private Key
A private key is a secret random value used to control funds and sign transactions.

### Public Key
Derived from private key using cryptographic math.
- In real blockchain: ECC (elliptic curve cryptography)
- In this assignment: simplified hash-based derivation

### Address
A shorter identifier derived from public key.
Used publicly to receive tokens/coins.

## 3. Practical Implementation
File: `wallet_keys.py`

We implement `SimpleWallet`:
- `generate_private_key()` using secure random bytes
- `derive_public_key(private_key)` using SHA-256 (toy)
- `generate_address(public_key)` by hashing public key and taking prefix

## 4. Why This Is Used
Wallet identity is central in blockchain:
- Address is public
- Private key is secret
- Ownership is proven cryptographically

## 5. Output
Run:
```bash
python wallet_keys.py
```
Output prints two wallets (Alice and Bob) with:
- private key
- public key
- address

## 6. Theoretical + Mathematical Background
Hashing function used:
- `pub = SHA256(priv)` (simplified educational model)
- `address = prefix(SHA256(pub))`

Real systems use:
- `pub = k * G` on elliptic curve
- Address from hashed public key (varies by chain)

## 7. Security Note
Never share private key in real systems.
This assignment prints keys only for demonstration.
