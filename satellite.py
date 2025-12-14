import time
import hashlib
from encryption import EncryptionSystem

class SatelliteSimulation:
    """Satellite simulation - receives and verifies commands"""
    def __init__(self, shared_key, blockchain):
        print("\n" + "="*60)
        print("SATELLITE SIMULATION SYSTEM")
        print("="*60)
        
        self.encryption_system = EncryptionSystem(shared_key)
        self.blockchain = blockchain
        
        self.status = "OPERATIONAL"
        self.executed_commands = []
        
        print("[SATELLITE] Systems initialized.")
        print(f"[SATELLITE] Status: {self.status}")
        print("[SATELLITE] Ready to receive commands.\n")
    
    def receive_and_verify_command(self, encrypted_command, expected_hash):
        """Receive and verify the encrypted command"""
        print("\n" + "="*60)
        print("COMMAND VERIFICATION PROCESS")
        print("="*60)
        
        # 1. Decrypt command
        print("[STEP 1] Decrypting command...")
        start_time = time.time()
        decrypted_command = self.encryption_system.decrypt_command(encrypted_command)
        decryption_time = (time.time() - start_time) * 1000
        
        if decrypted_command is None:
            print("[ERROR] Decryption failed. Command rejected.")
            return False
        
        print(f"[SUCCESS] Command decrypted in {decryption_time:.2f} ms")
        print(f"[INFO] Decrypted command: {decrypted_command}")
        
        # 2. Compute command hash
        print("\n[STEP 2] Calculating command hash...")
        command_hash = hashlib.sha256(decrypted_command.encode()).hexdigest()
        print(f"[INFO] Calculated hash: {command_hash[:32]}...")
        
        # 3. Verify against blockchain
        print("\n[STEP 3] Verifying against blockchain...")
        block = self.blockchain.find_command_block(command_hash)
        
        if block is None:
            print("[ALERT] Command not found in blockchain!")
            print("[ERROR] Unauthorized command detected. Execution denied.")
            self.log_security_event("UNAUTHORIZED_COMMAND", decrypted_command)
            return False
        
        print(f"[SUCCESS] Command found in blockchain (Block #{block.index})")
        
        # 4. Verify hash integrity
        print("\n[STEP 4] Verifying hash integrity...")
        if block.hash != expected_hash:
            print("[ALERT] Hash mismatch detected!")
            print(f"  Expected: {expected_hash[:32]}...")
            print(f"  Received: {block.hash[:32]}...")
            print("[ERROR] Command tampering detected. Execution denied.")
            self.log_security_event("TAMPERING_DETECTED", decrypted_command)
            return False
        
        print("[SUCCESS] Hash verification passed.")
        
        # 5. Execute command
        print("\n[STEP 5] Executing command...")
        self.execute_command(decrypted_command, block)
        
        return True
    
    def execute_command(self, command, block):
        """Execute the verified command"""
        print(f"\n[EXECUTING] Command: {command}")
        print(f"[INFO] Authorized by: {block.user_id}")
        print(f"[INFO] Timestamp: {block.timestamp}")
        
        # Simulate command execution delay
        time.sleep(0.5)
        
        # Simulate different command types
        if "ROTATE" in command.upper():
            print("[SATELLITE] Executing rotation maneuver...")
        elif "CAPTURE" in command.upper():
            print("[SATELLITE] Activating camera systems...")
        elif "TRANSMIT" in command.upper():
            print("[SATELLITE] Initiating data transmission...")
        elif "ADJUST" in command.upper():
            print("[SATELLITE] Adjusting orbital parameters...")
        else:
            print("[SATELLITE] Executing custom command...")
        
        time.sleep(0.5)
        
        print(f"[SUCCESS] Command '{command}' executed successfully!")
        
        # Log executed command
        self.executed_commands.append({
            'command': command,
            'user': block.user_id,
            'timestamp': block.timestamp,
            'block_index': block.index
        })
    
    def log_security_event(self, event_type, command):
        """Log security-related events"""
        print(f"\n[SECURITY LOG] Event: {event_type}")
        print(f"[SECURITY LOG] Command: {command}")
        print(f"[SECURITY LOG] Time: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Append to security log file
        with open("security_log.txt", "a") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} | {event_type} | {command}\n")
    
    def display_status(self):
        """Display current satellite status and executed commands"""
        print("\n" + "="*60)
        print("SATELLITE STATUS REPORT")
        print("="*60)
        print(f"Status: {self.status}")
        print(f"Total Commands Executed: {len(self.executed_commands)}")
        
        if self.executed_commands:
            print("\nRecent Commands:")
            for i, cmd in enumerate(self.executed_commands[-5:], 1):
                print(f"  {i}. {cmd['command']} (by {cmd['user']})")
        
        print("="*60)
    
    def run_test_scenario(self):
        """Run a test scenario with predefined commands"""
        print("\n" + "="*60)
        print("RUNNING TEST SCENARIO")
        print("="*60)
        
        # Test 1: Normal command
        print("\n[TEST 1] Testing normal command verification...")
        # This test runs with commands from ground_control.py.
        
        # Test 2: Unauthorized command
        print("\n[TEST 2] Testing unauthorized command detection...")
        fake_command = self.encryption_system.encrypt_command("FAKE_COMMAND")
        fake_hash = "0" * 64
        self.receive_and_verify_command(fake_command, fake_hash)
        
        print("\n[TEST] Test scenario completed.")


def main():
    """Start satellite simulation"""
    # Note: Works integrated with ground_control in actual use
    # This is a simple example for standalone testing
    
    print("Starting Satellite Simulation...")
    print("Waiting for commands from Ground Control...")
    
    # Read commands from a file (simulating incoming commands)
    try:
        with open("satellite_commands.txt", "r") as f:
            commands = f.readlines()
        
        if commands:
            print(f"\n[INFO] {len(commands)} command(s) received.")
        else:
            print("\n[INFO] No commands in queue.")
    
    except FileNotFoundError:
        print("\n[INFO] No command file found. Waiting for first command...")


if __name__ == "__main__":
    main()
