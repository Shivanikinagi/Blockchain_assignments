#!/usr/bin/env python3
"""
Automated demonstration of the File-Based Blockchain
This script showcases all features without requiring user input
"""

from file_blockchain import FileBlockchain, FileBlock
import time


def print_section(title):
    """Print a section header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)


def demo_blockchain():
    """Run complete demonstration of blockchain features"""
    
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║        FILE-BASED BLOCKCHAIN - AUTOMATED DEMONSTRATION            ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
    """)
    
    # 1. Initialize Blockchain
    print_section("1. INITIALIZING BLOCKCHAIN")
    blockchain = FileBlockchain(difficulty=3)
    time.sleep(1)
    
    # 2. Add blocks from files
    print_section("2. ADDING BLOCKS FROM FILES")
    blockchain.add_block_from_file("sample1.txt")
    time.sleep(0.5)
    blockchain.add_block_from_file("sample2.txt")
    time.sleep(0.5)
    
    # 3. Add block with direct content
    print_section("3. ADDING BLOCK WITH DIRECT CONTENT")
    blockchain.add_block_from_content(
        "contract.txt",
        """SMART CONTRACT AGREEMENT
        
Party A agrees to transfer 100 tokens to Party B
upon completion of the following conditions:
1. Delivery of goods by March 15, 2025
2. Quality inspection passed
3. Payment verification completed

Signed digitally on the blockchain.
"""
    )
    time.sleep(0.5)
    
    # 4. Show blockchain statistics
    print_section("4. BLOCKCHAIN STATISTICS")
    blockchain.get_chain_stats()
    time.sleep(1)
    
    # 5. Traverse the chain
    print_section("5. TRAVERSING ALL BLOCKS")
    blockchain.traverse_chain()
    time.sleep(1)
    
    # 6. Validate the chain (should pass)
    print_section("6. VALIDATING BLOCKCHAIN (SHOULD BE VALID)")
    blockchain.validate_chain()
    time.sleep(1)
    
    # 7. Find block by index
    print_section("7. FINDING BLOCK BY INDEX")
    print("Searching for block #2...")
    block = blockchain.find_block_by_index(2)
    if block:
        print(block)
    time.sleep(1)
    
    # 8. Find blocks by filename
    print_section("8. FINDING BLOCKS BY FILENAME")
    print("Searching for files named 'sample1.txt'...")
    blocks = blockchain.find_block_by_filename("sample1.txt")
    for block in blocks:
        print(f"Found: Block #{block.index} - {block.filename}")
    time.sleep(1)
    
    # 9. Search blocks by content
    print_section("9. SEARCHING BLOCKS BY CONTENT")
    print("Searching for blocks containing 'blockchain'...")
    blocks = blockchain.search_blocks("blockchain")
    print(f" Found {len(blocks)} block(s) containing 'blockchain':")
    for block in blocks:
        print(f"  - Block #{block.index}: {block.filename}")
    time.sleep(1)
    
    # 10. Attempt simple tampering
    print_section("10. DEMONSTRATING SIMPLE TAMPERING ATTACK")
    print("Attempting to modify block #2 content...")
    blockchain.tamper_block(2, new_content="HACKED! This content has been modified!")
    time.sleep(1)
    
    # 11. Restore and attempt sophisticated tampering
    print_section("11. DEMONSTRATING SOPHISTICATED TAMPERING ATTACK")
    # First restore the blockchain
    blockchain.load_blockchain()
    print("Original blockchain restored.")
    time.sleep(1)
    
    blockchain.attempt_sophisticated_tamper(
        1, 
        "This is tampered content with recalculated hashes!"
    )
    time.sleep(1)
    
    # 12. Final validation
    print_section("12. FINAL BLOCKCHAIN VALIDATION")
    blockchain.validate_chain()
    time.sleep(1)
    
    # 13. Summary
    print_section("13. DEMONSTRATION SUMMARY")
    print("""
 Successfully demonstrated:
   1. ✓ Blockchain initialization with genesis block
   2. ✓ Adding blocks from files
   3. ✓ Adding blocks with direct content
   4. ✓ Blockchain statistics display
   5. ✓ Chain traversal (viewing all blocks)
   6. ✓ Chain validation (integrity check)
   7. ✓ Finding blocks by index
   8. ✓ Finding blocks by filename
   9. ✓ Searching blocks by content
   10. ✓ Simple tampering detection
   11. ✓ Sophisticated tampering demonstration
   12. ✓ Automatic chain restoration
   
 Key Insights:
   - Blockchain detects ANY modification to existing blocks
   - Even sophisticated attacks require massive computational work
   - Proof-of-work makes tampering computationally expensive
   - Chain integrity is maintained through cryptographic links
   
 Blockchain data saved in: ./blockchain_data/blockchain.json
    """)


if __name__ == "__main__":
    demo_blockchain()
