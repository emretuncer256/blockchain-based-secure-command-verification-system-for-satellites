import time
import hashlib
from blockchain import Blockchain
from authentication import AuthenticationSystem
from encryption import EncryptionSystem

class GroundControl:
    """Ground station control system"""
    def __init__(self):
        print("\n" + "="*60)
        print("INITIALIZING GROUND CONTROL STATION")
        print("="*60)
        
        self.blockchain = Blockchain()
        self.auth_system = AuthenticationSystem()
        self.encryption_system = EncryptionSystem()
        
        # Encryption key shared via satellite
        self.shared_key = self.encryption_system.get_key()
        
        print("[GROUND CONTROL] All systems initialized successfully.\n")
    
    def start(self):
        """Start ground control operations"""
        # User authentication
        if not self.auth_system.login():
            print("[SYSTEM] Access denied. Shutting down.")
            return
        
        # Main menu
        self.main_menu()
    
    def main_menu(self):
        """Main menu for ground control"""
        while True:
            print("\n" + "="*60)
            print("GROUND CONTROL - MAIN MENU")
            print("="*60)
            print("1. Send Command to Satellite")
            print("2. View Blockchain Ledger")
            print("3. Verify Blockchain Integrity")
            print("4. Display Command History")
            print("5. Logout")
            print("="*60)
            
            choice = input("Select option: ").strip()
            
            if choice == "1":
                self.send_command()
            elif choice == "2":
                self.blockchain.display_chain()
            elif choice == "3":
                self.verify_blockchain()
            elif choice == "4":
                self.display_command_history()
            elif choice == "5":
                self.logout()
                break
            else:
                print("[ERROR] Invalid option. Please try again.")
    
    def send_command(self):
        """Send command to satellite"""
        print("\n" + "-"*60)
        print("SEND COMMAND TO SATELLITE")
        print("-"*60)
        
        # Receive command input
        command = input("Enter command: ").strip()
        
        if not command:
            print("[ERROR] Command cannot be empty.")
            return
        
        # Encrypt command
        start_time = time.time()
        encrypted_command = self.encryption_system.encrypt_command(command)
        
        if encrypted_command is None:
            print("[ERROR] Command encryption failed.")
            return
        
        # Add command to blockchain
        user_id = self.auth_system.get_current_user()
        block = self.blockchain.add_block(command, user_id)
        
        encryption_time = (time.time() - start_time) * 1000  # ms
        
        # Display success message
        print("\n[SUCCESS] Command processed successfully!")
        print(f"  Command: {command}")
        print(f"  User: {user_id}")
        print(f"  Block Index: {block.index}")
        print(f"  Block Hash: {block.hash[:32]}...")
        print(f"  Encrypted: {encrypted_command[:40]}...")
        print(f"  Processing Time: {encryption_time:.2f} ms")
        
        # Simulate transmission delay
        print("\n[TRANSMISSION] Sending encrypted command to satellite...")
        time.sleep(1)  # Simulated delay
        print("[TRANSMISSION] Command transmitted successfully.")
        
        # Send to satellite simulation (will run in a separate file)
        self.save_command_for_satellite(encrypted_command, block.hash)
    
    def save_command_for_satellite(self, encrypted_command, block_hash):
        """Save the command for the satellite"""
        # In the real system, this is sent over the network
        # In the simulation, we write it to a file
        with open("satellite_commands.txt", "a") as f:
            f.write(f"{encrypted_command}|{block_hash}\n")
    
    def verify_blockchain(self):
        """Verify blockchain integrity"""
        print("\n" + "-"*60)
        print("BLOCKCHAIN INTEGRITY VERIFICATION")
        print("-"*60)
        
        start_time = time.time()
        is_valid = self.blockchain.is_chain_valid()
        verification_time = (time.time() - start_time) * 1000
        
        if is_valid:
            print("[SUCCESS] Blockchain integrity verified!")
            print(f"  Total Blocks: {len(self.blockchain.chain)}")
            print(f"  Verification Time: {verification_time:.2f} ms")
        else:
            print("[ALERT] Blockchain integrity compromised!")
            print("[WARNING] Possible tampering detected!")
    
    def display_command_history(self):
        """Display command history from blockchain"""
        print("\n" + "-"*60)
        print("COMMAND HISTORY")
        print("-"*60)
        
        if len(self.blockchain.chain) <= 1:
            print("[INFO] No commands sent yet.")
            return
        
        for i, block in enumerate(self.blockchain.chain[1:], 1):
            print(f"\n{i}. Command: {block.command}")
            print(f"   User: {block.user_id}")
            print(f"   Time: {block.timestamp}")
            print(f"   Block Hash: {block.hash[:32]}...")
    
    def logout(self):
        self.auth_system.logout()
        print("\n[SYSTEM] Logged out successfully. Goodbye!")
    
    def get_shared_key(self):
        """Get the shared key (for synchronization with the satellite)"""
        return self.shared_key
    
    def get_blockchain(self):
        return self.blockchain


if __name__ == "__main__":
    ground_control = GroundControl()
    ground_control.start()
