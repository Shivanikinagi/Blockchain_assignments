# File-Based Blockchain System

A fully functional blockchain implementation that stores file contents as blocks, with complete validation, search, and tampering detection capabilities.

## 🚀 Features

### Core Functionality
1. **Add Blocks from Files** - Read any file and add its content as a block
2. **Add Blocks with Content** - Create blocks with direct text input
3. **Validate Chain** - Detect any tampering or modifications
4. **Traverse Chain** - View all blocks in the blockchain
5. **Find Blocks** - Search by index, filename, hash, or content
6. **Tampering Detection** - Demonstrate both simple and sophisticated attacks
7. **Persistent Storage** - Save and load blockchain from JSON

### Security Features
- **SHA-256 Hashing** - Cryptographic fingerprints for each block
- **Proof-of-Work** - Computational difficulty prevents easy tampering
- **Chain Linking** - Each block references the previous hash
- **Automatic Validation** - Integrity checks before adding blocks
- **Tamper Detection** - Immediate detection of any modifications

## 📁 Files

- `file_blockchain.py` - Main blockchain implementation with interactive menu
- `demo_blockchain.py` - Automated demonstration of all features
- `sample1.txt` - Sample file about blockchain technology
- `sample2.txt` - Sample meeting notes
- `blockchain_data/blockchain.json` - Persistent blockchain storage

## 🎯 How It Works

### Block Structure
Each block contains:
```python
{
    "index": 0,              # Position in chain
    "timestamp": 1234567890, # When created
    "filename": "doc.txt",   # File name
    "file_content": "...",   # The actual content
    "previous_hash": "...",  # Links to previous block
    "nonce": 5756,          # Proof-of-work solution
    "hash": "000abc..."     # Block's unique fingerprint
}
```

### Mining Process
1. Create a new block with content
2. Calculate hash of block data
3. Check if hash starts with required zeros (difficulty)
4. If not, increment nonce and try again
5. When valid hash found, block is mined

### Validation Process
For each block in the chain:
1. Verify previous_hash matches the actual previous block's hash
2. Recompute the hash and verify it matches stored hash
3. Check that hash meets proof-of-work requirement (leading zeros)
4. If any check fails, chain is invalid

## 🔧 Usage

### Interactive Mode
```bash
python file_blockchain.py
```

This launches an interactive menu with options:
1. Add block from file
2. Add block with content
3. Validate blockchain
4. Traverse all blocks
5. Find block by index
6. Find block by filename
7. Search blocks by content
8. Tamper with a block (simple)
9. Tamper with a block (sophisticated)
10. Show blockchain statistics
0. Exit

### Automated Demo
```bash
python demo_blockchain.py
```

Runs a complete demonstration showing all features automatically.

## 💡 Key Concepts Demonstrated

### 1. Immutability
Once a block is added, any change to its content breaks the chain:
- Changing content changes the hash
- This breaks the next block's previous_hash link
- Validation immediately detects the break

### 2. Proof-of-Work
Mining requires computational effort:
- Hash must start with specific number of zeros
- Difficulty = 3 means hash needs "000..." prefix
- Higher difficulty = exponentially more work
- Makes tampering expensive

### 3. Chain Integrity
Blocks are cryptographically linked:
- Each block contains previous block's hash
- Changing block N breaks block N+1, N+2, etc.
- Attacker must recalculate ALL subsequent blocks
- In real blockchains with many nodes, this is infeasible

## 🔐 Tampering Demonstrations

### Simple Tampering
Changes block content without recalculating hash:
```python
blockchain.tamper_block(2, new_content="HACKED!")
blockchain.validate_chain()  # Returns False - tampering detected!
```

Result: **Immediately detected** because hash no longer matches content.

### Sophisticated Tampering
Recalculates hashes for tampered block and all subsequent blocks:
```python
blockchain.attempt_sophisticated_tamper(1, "New content")
```

Result: **Technically successful** but requires:
- Recalculating all subsequent blocks
- Performing all proof-of-work again
- Massive computational cost
- In distributed blockchain, would need to outpace entire network

## 📊 Example Output

```
╔════════════════════════════════════════════════════════════════╗
║ Block #0001
╠════════════════════════════════════════════════════════════════╣
║ Filename: sample1.txt
║ Timestamp: 2026-02-05 08:06:30
║ Content Preview: This is a sample document about blockchain...
║ Previous Hash: 000eb11b658b4cb2...
║ Current Hash:  000a32594c076041...
║ Nonce: 7016
╚════════════════════════════════════════════════════════════════╝
```

## 🎓 Educational Value

This implementation demonstrates:

1. **Blockchain Fundamentals**
   - How blocks link together
   - Why tampering is detected
   - How proof-of-work protects integrity

2. **Cryptography in Action**
   - SHA-256 hashing
   - Hash collision resistance
   - Deterministic fingerprinting

3. **Security Principles**
   - Immutability through linking
   - Computational cost of attacks
   - Validation vs performance tradeoffs

4. **Data Structures**
   - Linked list with cryptographic binding
   - Persistent storage
   - Search and retrieval

## 🔬 Advanced Features

### Search Capabilities
```python
# Find by index
block = blockchain.find_block_by_index(2)

# Find by filename
blocks = blockchain.find_block_by_filename("sample1.txt")

# Find by hash
block = blockchain.find_block_by_hash("000abc...")

# Search content
blocks = blockchain.search_blocks("blockchain")
```

### Statistics
```python
blockchain.get_chain_stats()
```
Shows:
- Total blocks
- Difficulty level
- Total content size
- Creation timestamps
- Unique files

## ⚙️ Configuration

Adjust difficulty in initialization:
```python
blockchain = FileBlockchain(difficulty=4)  # Harder mining
blockchain = FileBlockchain(difficulty=2)  # Easier mining
```

Difficulty levels:
- 1-2: Very fast (testing)
- 3-4: Moderate (demonstration)
- 5-6: Slow (realistic)
- 7+: Very slow (production-like)

## 🎯 Real-World Applications

This concept extends to:
- **Document Management** - Tamper-proof records
- **Supply Chain** - Track product authenticity
- **Medical Records** - Immutable patient data
- **Legal Contracts** - Verifiable agreements
- **Audit Trails** - Unchangeable logs
- **Version Control** - File history tracking

## 🚦 Getting Started

1. Clone or download the files
2. Ensure Python 3.7+ is installed
3. Run demo: `python demo_blockchain.py`
4. Or run interactive: `python file_blockchain.py`
5. Try adding your own files!

## 📝 Code Examples

### Adding a File
```python
from file_blockchain import FileBlockchain

bc = FileBlockchain(difficulty=3)
bc.add_block_from_file("myfile.txt")
bc.validate_chain()  # Should be True
```

### Adding Content Directly
```python
bc.add_block_from_content(
    "notes.txt",
    "These are my important notes that will be immutable!"
)
```

### Searching
```python
# Find all blocks with "important" in content
results = bc.search_blocks("important")
for block in results:
    print(f"Found in block #{block.index}")
```

## 🎨 Features Summary

✅ File-based blocks
✅ Content-based blocks  
✅ SHA-256 hashing
✅ Proof-of-work mining
✅ Chain validation
✅ Tampering detection
✅ Block traversal
✅ Multi-search capabilities
✅ Persistent storage
✅ Interactive menu
✅ Automated demo
✅ Statistics display
✅ Educational tampering demos

## 🔍 What This Teaches

- Why blockchain is immutable
- How proof-of-work secures data
- Why distributed consensus matters
- Cost of attacking blockchain
- Trade-offs in blockchain design
- Practical cryptography applications

## 🎓 Perfect For

- Learning blockchain concepts
- Understanding cryptographic hashing
- Teaching data structure security
- Demonstrating immutability
- Academic projects
- Security education

---

**Note**: This is an educational implementation. Production blockchains include additional features like:
- Network consensus (Byzantine Fault Tolerance)
- Merkle trees for efficiency
- Smart contracts
- Distributed nodes
- Transaction pools
- Wallet management
