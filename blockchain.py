import hashlib
from datetime import datetime

class Block:
    """Each block in the blockchain"""
    def __init__(self, index, timestamp, command, user_id, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.command = command
        self.user_id = user_id
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()
    
    def calculate_hash(self):
        """Calculate the block's hash"""
        block_string = f"{self.index}{self.timestamp}{self.command}{self.user_id}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def __str__(self):
        return f"Block #{self.index}\n  Time: {self.timestamp}\n  Command: {self.command}\n  User: {self.user_id}\n  Hash: {self.hash[:16]}...\n  Prev Hash: {self.previous_hash[:16]}..."


class Blockchain:
    """Blockchain structure for storing commands"""
    def __init__(self):
        self.chain = []
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """Create the first block (Genesis Block)"""
        genesis_block = Block(0, str(datetime.now()), "GENESIS_BLOCK", "SYSTEM", "0")
        self.chain.append(genesis_block)
        print("[BLOCKCHAIN] Genesis block created successfully.")
    
    def get_latest_block(self):
        """Get the latest block in the chain"""
        return self.chain[-1]
    
    def add_block(self, command, user_id):
        """Add a new command block"""
        previous_block = self.get_latest_block()
        new_index = previous_block.index + 1
        new_timestamp = str(datetime.now())
        new_block = Block(new_index, new_timestamp, command, user_id, previous_block.hash)
        
        self.chain.append(new_block)
        print(f"[BLOCKCHAIN] Block #{new_index} added to chain.")
        return new_block
    
    def is_chain_valid(self):
        """Verify the integrity of the blockchain"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check hash validity
            if current_block.hash != current_block.calculate_hash():
                print(f"[ERROR] Block #{i} hash is invalid!")
                return False
            
            # Check previous block link
            if current_block.previous_hash != previous_block.hash:
                print(f"[ERROR] Block #{i} previous_hash doesn't match!")
                return False
        
        return True
    
    def display_chain(self):
        """Display the entire chain"""
        print("\n" + "="*60)
        print("BLOCKCHAIN LEDGER")
        print("="*60)
        for block in self.chain:
            print(block)
            print("-"*60)
        print(f"Total Blocks: {len(self.chain)}")
        print(f"Chain Valid: {self.is_chain_valid()}")
        print("="*60 + "\n")
    
    def find_command_block(self, command_hash):
        """Find block by command hash"""
        for block in self.chain:
            if hashlib.sha256(block.command.encode()).hexdigest() == command_hash:
                return block
        return None
