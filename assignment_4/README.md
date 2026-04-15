# Assignment 4: Transaction Simulation + Double-Spending Prevention

## 1. Objective
Simulate a transfer between two wallets and enforce simple double-spending prevention.

## 2. Theory
### Double Spending
Double spending means trying to spend the same funds more than once.
In real blockchains, this is prevented by:
- Consensus rules
- Transaction validation
- UTXO/account state checks

### Our Simplified Rule
A transaction is valid only if:
- `amount > 0`
- `sender_balance >= amount`

## 3. Practical Implementation
File: `transaction_double_spend.py`

Components:
- `Wallet` (name + balance)
- `SimpleLedger`:
  - `transfer()` validates and updates balances
  - `show_balances()` prints current state

## 4. Why This Rule Works
If sender has insufficient funds, transfer is rejected.
So same funds cannot be spent again after first transfer.

## 5. Expected Output
Run:
```bash
python transaction_double_spend.py
```
You should see:
- Initial balances
- First valid transfer succeeds
- Second overspend transfer rejected

## 6. Backend Logic (Math)
Balance update equations for valid transfer:
- `sender_new = sender_old - amount`
- `receiver_new = receiver_old + amount`

Validation inequality:
- `sender_old >= amount`

## 7. Real-World Connection
- Bitcoin uses UTXO model
- Ethereum uses account state model
Both enforce non-negative spendable balance/value during validation.
