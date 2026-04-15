import hashlib
import json
import time
import os
from pathlib import Path
from typing import Optional, Dict, List
from datetime import datetime


class FileBlock:
    """Represents a block in the blockchain that stores file content"""
    
    def __init__(self, index: int, timestamp: float, filename: str, 
                 file_content: str, previous_hash: str, nonce: int = 0):
        self.index = index
        self.timestamp = timestamp
        self.filename = filename
        self.file_content = file_content
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.compute_hash()
        
    def compute_hash(self) -> str:
        """Compute SHA-256 hash of the block"""
        block_data = {
            "index": self.index,
            "timestamp": self.timestamp,
            "filename": self.filename,
            "file_content": self.file_content,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }
        block_string = json.dumps(block_data, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def to_dict(self) -> Dict:
        """Convert block to dictionary for saving"""
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "filename": self.filename,
            "file_content": self.file_content,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'FileBlock':
        """Create block from dictionary"""
        block = cls(
            index=data["index"],
            timestamp=data["timestamp"],
            filename=data["filename"],
            file_content=data["file_content"],
            previous_hash=data["previous_hash"],
            nonce=data["nonce"]
        )
        block.hash = data["hash"]
        return block
    
    def __str__(self) -> str:
        """String representation of block"""
        timestamp_str = datetime.fromtimestamp(self.timestamp).strftime('%Y-%m-%d %H:%M:%S')
        content_preview = self.file_content[:50] + "..." if len(self.file_content) > 50 else self.file_content
        return f"""
╔════════════════════════════════════════════════════════════════╗
║ Block #{self.index:04d}
╠════════════════════════════════════════════════════════════════╣
║ Filename: {self.filename}
║ Timestamp: {timestamp_str}
║ Content Preview: {content_preview}
║ Previous Hash: {self.previous_hash[:16]}...
║ Current Hash:  {self.hash[:16]}...
║ Nonce: {self.nonce}
╚════════════════════════════════════════════════════════════════╝
"""


class FileBlockchain:
    """Blockchain for managing file-based blocks"""
    
    def __init__(self, difficulty: int = 4, storage_path: str = "./blockchain_data"):
        self.chain: List[FileBlock] = []
        self.difficulty = difficulty
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)
        self.blockchain_file = self.storage_path / "blockchain.json"
        
        # Load existing blockchain or create genesis block
        if self.blockchain_file.exists():
            self.load_blockchain()
        else:
            self.create_genesis_block()
    
    def create_genesis_block(self):
        """Create the first block in the blockchain"""
        print(" Creating Genesis Block...")
        genesis = FileBlock(
            index=0,
            timestamp=time.time(),
            filename="genesis.txt",
            file_content="Genesis Block - The Beginning of the Chain",
            previous_hash="0" * 64
        )
        self.mine_block(genesis)
        self.chain.append(genesis)
        self.save_blockchain()
        print(" Genesis Block Created!")
    
    @property
    def last_block(self) -> FileBlock:
        """Get the last block in the chain"""
        return self.chain[-1]
    
    def is_valid_proof(self, block: FileBlock) -> bool:
        """Check if block hash meets difficulty requirement"""
        return block.hash.startswith("0" * self.difficulty)
    
    def mine_block(self, block: FileBlock) -> FileBlock:
        """Mine a block using proof-of-work"""
        print(f"Mining block #{block.index}...", end="", flush=True)
        start_time = time.time()
        attempts = 0
        
        while True:
            block.hash = block.compute_hash()
            if self.is_valid_proof(block):
                mining_time = time.time() - start_time
                print(f"  Mined in {mining_time:.2f}s with {attempts} attempts")
                return block
            block.nonce += 1
            attempts += 1
            
            if attempts % 10000 == 0:
                print(".", end="", flush=True)
    
    def add_block_from_file(self, filepath: str) -> Optional[FileBlock]:
        """
        Add a new block by reading content from a file
        
        Args:
            filepath: Path to the file to add as a block
            
        Returns:
            The created block or None if failed
        """
        try:
            file_path = Path(filepath)
            
            if not file_path.exists():
                print(f" Error: File '{filepath}' not found!")
                return None
            
            # Read file content
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            print(f"\nAdding file: {file_path.name}")
            print(f"Content size: {len(content)} bytes")
            
            # Create new block
            new_block = FileBlock(
                index=self.last_block.index + 1,
                timestamp=time.time(),
                filename=file_path.name,
                file_content=content,
                previous_hash=self.last_block.hash
            )
            
            # Mine the block
            self.mine_block(new_block)
            
            # Validate before adding
            if new_block.previous_hash != self.last_block.hash or not self.is_valid_proof(new_block):
                print("Invalid block - rejected!")
                return None
            
            # Add to chain
            self.chain.append(new_block)
            self.save_blockchain()
            
            print(f"Block #{new_block.index} added successfully!")
            return new_block
            
        except Exception as e:
            print(f"Error adding block: {e}")
            return None
    
    def add_block_from_content(self, filename: str, content: str) -> Optional[FileBlock]:
        """
        Add a new block with content directly (without reading from file)
        
        Args:
            filename: Name for the file
            content: Content to store in the block
            
        Returns:
            The created block or None if failed
        """
        try:
            print(f"\nCreating block with content for: {filename}")
            print(f"Content size: {len(content)} bytes")
            
            # Create new block
            new_block = FileBlock(
                index=self.last_block.index + 1,
                timestamp=time.time(),
                filename=filename,
                file_content=content,
                previous_hash=self.last_block.hash
            )
            
            # Mine the block
            self.mine_block(new_block)
            
            # Validate before adding
            if new_block.previous_hash != self.last_block.hash or not self.is_valid_proof(new_block):
                print("Invalid block - rejected!")
                return None
            
            # Add to chain
            self.chain.append(new_block)
            self.save_blockchain()
            
            print(f"Block #{new_block.index} added successfully!")
            return new_block
            
        except Exception as e:
            print(f"Error adding block: {e}")
            return None
    
    def validate_chain(self) -> bool:
        """
        Validate the entire blockchain
        
        Returns:
            True if chain is valid, False otherwise
        """
        print("\nValidating blockchain...")
        
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check if previous hash matches
            if current_block.previous_hash != previous_block.hash:
                print(f" Block #{i}: Previous hash mismatch!")
                print(f"   Expected: {previous_block.hash[:16]}...")
                print(f"   Got:      {current_block.previous_hash[:16]}...")
                return False
            
            # Check if hash is correctly computed
            if current_block.compute_hash() != current_block.hash:
                print(f" Block #{i}: Hash has been tampered!")
                print(f"   Stored hash:   {current_block.hash[:16]}...")
                print(f"   Computed hash: {current_block.compute_hash()[:16]}...")
                return False
            
            # Check proof of work
            if not self.is_valid_proof(current_block):
                print(f"Block #{i}: Invalid proof of work!")
                return False
        
        print("Blockchain is VALID!")
        return True
    
    def traverse_chain(self):
        """Display all blocks in the blockchain"""
        print("\n" + "="*68)
        print(f"{'BLOCKCHAIN TRAVERSAL':^68}")
        print(f"{'Total Blocks: ' + str(len(self.chain)):^68}")
        print("="*68)
        
        for block in self.chain:
            print(block)
    
    def find_block_by_index(self, index: int) -> Optional[FileBlock]:
        """Find a block by its index"""
        if 0 <= index < len(self.chain):
            return self.chain[index]
        return None
    
    def find_block_by_filename(self, filename: str) -> List[FileBlock]:
        """Find all blocks with a specific filename"""
        return [block for block in self.chain if block.filename == filename]
    
    def find_block_by_hash(self, hash_value: str) -> Optional[FileBlock]:
        """Find a block by its hash"""
        for block in self.chain:
            if block.hash == hash_value or block.hash.startswith(hash_value):
                return block
        return None
    
    def search_blocks(self, search_term: str) -> List[FileBlock]:
        """Search for blocks containing a specific term in content"""
        return [block for block in self.chain if search_term.lower() in block.file_content.lower()]
    
    def tamper_block(self, block_index: int, new_content: str = None, 
                     new_filename: str = None) -> bool:
        """
        Attempt to tamper with a block (for demonstration purposes)
        
        Args:
            block_index: Index of block to tamper
            new_content: New content to inject (optional)
            new_filename: New filename to set (optional)
            
        Returns:
            True if tampering succeeded, False otherwise
        """
        print(f"\nATTEMPTING TO TAMPER WITH BLOCK #{block_index}...")
        
        if block_index >= len(self.chain):
            print(f"Block #{block_index} does not exist!")
            return False
        
        block = self.chain[block_index]
        
        print(f"Original content preview: {block.file_content[:50]}...")
        
        if new_content:
            block.file_content = new_content
            print(f" Changed content to: {new_content[:50]}...")
        
        if new_filename:
            block.filename = new_filename
            print(f"Changed filename to: {new_filename}")
        
        print("\nValidating chain after tampering...")
        is_valid = self.validate_chain()
        
        if not is_valid:
            print("TAMPERING DETECTED! The blockchain is now INVALID!")
            print("The chain integrity has been compromised.")
        else:
            print("Chain still valid (this shouldn't happen if tampering occurred)")
        
        return not is_valid
    
    def attempt_sophisticated_tamper(self, block_index: int, new_content: str):
        """
        Attempt sophisticated tampering by recalculating hashes
        (Shows why proof-of-work is important)
        
        Args:
            block_index: Index of block to tamper
            new_content: New content to inject
        """
        print(f"\nATTEMPTING SOPHISTICATED TAMPERING ON BLOCK #{block_index}...")
        print(" Strategy: Modify content AND recalculate all subsequent hashes")
        
        if block_index >= len(self.chain):
            print(f"Block #{block_index} does not exist!")
            return
        
        # Store original state
        original_chain = [block.to_dict() for block in self.chain]
        
        print(f"\nStep 1: Modifying block #{block_index} content...")
        self.chain[block_index].file_content = new_content
        
        print(f"Step 2: Recalculating hash for block #{block_index}...")
        self.chain[block_index].nonce = 0
        self.mine_block(self.chain[block_index])
        
        print(f"Step 3: Updating all subsequent blocks...")
        for i in range(block_index + 1, len(self.chain)):
            print(f"   Recalculating block #{i}...")
            self.chain[i].previous_hash = self.chain[i-1].hash
            self.chain[i].nonce = 0
            self.mine_block(self.chain[i])
        
        print(f"\nValidating tampered chain...")
        is_valid = self.validate_chain()
        
        total_time = sum((datetime.fromtimestamp(self.chain[i].timestamp) - 
                         datetime.fromtimestamp(self.chain[i-1].timestamp)).total_seconds() 
                         for i in range(block_index + 1, len(self.chain)))
        
        print(f"\nTampering Results:")
        print(f"   Blocks recalculated: {len(self.chain) - block_index}")
        print(f"   Computational work required: {total_time:.2f} seconds")
        print(f"   Chain valid after tampering: {is_valid}")
        
        if is_valid:
            print("\n Key Insight: While technically successful, this attack required:")
            print(f"   - Recalculating {len(self.chain) - block_index} blocks")
            print(f"   - Performing all proof-of-work computations again")
            print(f"   - In a real blockchain, this would be computationally infeasible!")
        
        # Restore original chain
        print("\n Restoring original blockchain...")
        self.chain = [FileBlock.from_dict(data) for data in original_chain]
        print("Original blockchain restored!")
    
    def save_blockchain(self):
        """Save blockchain to JSON file"""
        chain_data = [block.to_dict() for block in self.chain]
        with open(self.blockchain_file, 'w') as f:
            json.dump(chain_data, f, indent=2)
    
    def load_blockchain(self):
        """Load blockchain from JSON file"""
        with open(self.blockchain_file, 'r') as f:
            chain_data = json.load(f)
        self.chain = [FileBlock.from_dict(data) for data in chain_data]
        print(f"Loaded blockchain with {len(self.chain)} blocks")
    
    def get_chain_stats(self):
        """Display blockchain statistics"""
        print("\n" + "="*68)
        print(f"{'BLOCKCHAIN STATISTICS':^68}")
        print("="*68)
        print(f"Total Blocks:        {len(self.chain)}")
        print(f"Difficulty:          {self.difficulty} (requires {'0' * self.difficulty} prefix)")
        print(f"Storage Path:        {self.storage_path}")
        
        if len(self.chain) > 0:
            total_content = sum(len(block.file_content) for block in self.chain)
            print(f"Total Content Size:  {total_content} bytes ({total_content/1024:.2f} KB)")
            
            creation_time = datetime.fromtimestamp(self.chain[0].timestamp)
            last_time = datetime.fromtimestamp(self.chain[-1].timestamp)
            print(f"Chain Created:       {creation_time.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Last Block Added:    {last_time.strftime('%Y-%m-%d %H:%M:%S')}")
            
            unique_files = len(set(block.filename for block in self.chain))
            print(f"Unique Filenames:    {unique_files}")
        
        print("="*68)


def main():
    """Interactive demonstration of the file blockchain"""
    
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║           FILE-BASED BLOCKCHAIN DEMONSTRATION                     ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
    """)
    
    # Initialize blockchain
    blockchain = FileBlockchain(difficulty=3)
    
    # Menu
    while True:
        print("\n" + "="*68)
        print("MENU OPTIONS:")
        print("="*68)
        print("1. Add block from file")
        print("2. Add block with content")
        print("3. Validate blockchain")
        print("4. Traverse all blocks")
        print("5. Find block by index")
        print("6. Find block by filename")
        print("7. Search blocks by content")
        print("8. Tamper with a block (simple)")
        print("9. Tamper with a block (sophisticated)")
        print("10. Show blockchain statistics")
        print("0. Exit")
        print("="*68)
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == "1":
            filepath = input("Enter file path: ").strip()
            blockchain.add_block_from_file(filepath)
            
        elif choice == "2":
            filename = input("Enter filename: ").strip()
            print("Enter content (type 'END' on a new line to finish):")
            lines = []
            while True:
                line = input()
                if line == "END":
                    break
                lines.append(line)
            content = "\n".join(lines)
            blockchain.add_block_from_content(filename, content)
            
        elif choice == "3":
            blockchain.validate_chain()
            
        elif choice == "4":
            blockchain.traverse_chain()
            
        elif choice == "5":
            index = int(input("Enter block index: "))
            block = blockchain.find_block_by_index(index)
            if block:
                print(block)
            else:
                print(f"Block #{index} not found!")
                
        elif choice == "6":
            filename = input("Enter filename: ").strip()
            blocks = blockchain.find_block_by_filename(filename)
            if blocks:
                print(f"\nFound {len(blocks)} block(s) with filename '{filename}':")
                for block in blocks:
                    print(block)
            else:
                print(f"No blocks found with filename '{filename}'")
                
        elif choice == "7":
            search_term = input("Enter search term: ").strip()
            blocks = blockchain.search_blocks(search_term)
            if blocks:
                print(f"\nFound {len(blocks)} block(s) containing '{search_term}':")
                for block in blocks:
                    print(block)
            else:
                print(f"No blocks found containing '{search_term}'")
                
        elif choice == "8":
            index = int(input("Enter block index to tamper: "))
            new_content = input("Enter new content (or press Enter to skip): ").strip()
            new_filename = input("Enter new filename (or press Enter to skip): ").strip()
            blockchain.tamper_block(
                index, 
                new_content if new_content else None,
                new_filename if new_filename else None
            )
            
        elif choice == "9":
            index = int(input("Enter block index to tamper: "))
            new_content = input("Enter new content: ").strip()
            blockchain.attempt_sophisticated_tamper(index, new_content)
            
        elif choice == "10":
            blockchain.get_chain_stats()
            
        elif choice == "0":
            print("\nGoodbye!")
            break
            
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
