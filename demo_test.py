# -*- coding: utf-8 -*-
"""
Demo Test Script - Blockchain Satellite Command System
This script automatically tests all features of the system
"""

from blockchain import Blockchain
from authentication import AuthenticationSystem
from encryption import EncryptionSystem
from ground_control import GroundControl
from satellite import SatelliteSimulation
import time

def print_section(title):
    """Print section title"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def test_blockchain():
    """Test blockchain module"""
    print_section("TEST 1: BLOCKCHAIN MODULE")
    
    blockchain = Blockchain()
    
    # Add a few blocks
    blockchain.add_block("TEST_COMMAND_1", "admin")
    blockchain.add_block("TEST_COMMAND_2", "operator1")
    blockchain.add_block("TEST_COMMAND_3", "admin")
    
    # Display the chain
    blockchain.display_chain()
    
    # Integrity check
    print("\n[TEST] Blockchain integrity check...")
    is_valid = blockchain.is_chain_valid()
    print(f"[RESULT] Blockchain is {'VALID [OK]' if is_valid else 'INVALID [FAIL]'}")
    
    return blockchain

def test_authentication():
    """Test authentication module"""
    print_section("TEST 2: AUTHENTICATION MODULE")
    
    auth = AuthenticationSystem()
    
    # Test users
    test_cases = [
        ("admin", "admin123", True),
        ("admin", "wrongpass", False),
        ("operator1", "op123", True),
        ("hacker", "hack123", False)
    ]
    
    for username, password, expected in test_cases:
        result = auth.authenticate(username, password)
        status = "[OK] PASS" if result == expected else "[X] FAIL"
        print(f"[TEST] User: {username:12} | Password: {password:12} | Expected: {expected:5} | {status}")
    
    return auth

def test_encryption():
    """Test encryption module"""
    print_section("TEST 3: ENCRYPTION MODULE")
    
    enc = EncryptionSystem()
    
    test_commands = [
        "ROTATE_ANTENNA_45_DEGREES",
        "CAPTURE_IMAGE_SECTOR_A",
        "TRANSMIT_DATA_PACKAGE_1"
    ]
    
    for cmd in test_commands:
        print(f"\n[TEST] Original command: {cmd}")
        
        # Encrypt
        encrypted = enc.encrypt_command(cmd)
        print(f"[TEST] Encrypted: {encrypted[:50]}...")
        
        # Decrypt
        decrypted = enc.decrypt_command(encrypted)
        print(f"[TEST] Decrypted: {decrypted}")
        
        # Verification
        if cmd == decrypted:
            print("[RESULT] Encryption/Decryption: [OK] PASS")
        else:
            print("[RESULT] Encryption/Decryption: [X] FAIL")
    
    return enc

def test_integrated_system():
    """Test integrated system"""
    print_section("TEST 4: INTEGRATED SYSTEM TEST")
    
    print("\n[INIT] Initializing Ground Control...")
    ground_control = GroundControl()
    
    # Auto-login for testing
    ground_control.auth_system.current_user = "admin"
    print("[INFO] Auto-login as 'admin' for testing")
    
    print("\n[INIT] Initializing Satellite Simulation...")
    satellite = SatelliteSimulation(
        ground_control.get_shared_key(),
        ground_control.get_blockchain()
    )
    
    # Test commands
    test_commands = [
        "ROTATE_ANTENNA_45_DEGREES",
        "CAPTURE_IMAGE_SECTOR_A",
        "TRANSMIT_DATA_PACKAGE_1",
        "ADJUST_ORBIT_ALTITUDE_500KM"
    ]
    
    print(f"\n[TEST] Sending {len(test_commands)} commands to satellite...")
    
    success_count = 0
    
    for i, command in enumerate(test_commands, 1):
        print(f"\n{'-'*70}")
        print(f"Command {i}/{len(test_commands)}: {command}")
        print(f"{'-'*70}")
        
        # Ground Control: Encrypt and add to blockchain
        encrypted_cmd = ground_control.encryption_system.encrypt_command(command)
        block = ground_control.blockchain.add_block(command, "admin")
        
        print(f"[GROUND] Block #{block.index} created")
        print(f"[GROUND] Hash: {block.hash[:32]}...")
        
        # Satellite: Verify and execute
        result = satellite.receive_and_verify_command(encrypted_cmd, block.hash)
        
        if result:
            success_count += 1
            print("[RESULT] [OK] Command executed successfully")
        else:
            print("[RESULT] [X] Command execution failed")
    
    # Test results
    print_section("TEST RESULTS SUMMARY")
    
    print(f"\nTotal Commands Sent: {len(test_commands)}")
    print(f"Successful Executions: {success_count}")
    print(f"Failed Executions: {len(test_commands) - success_count}")
    print(f"Success Rate: {(success_count/len(test_commands)*100):.1f}%")
    
    # Blockchain status
    print("\n[INFO] Final blockchain state:")
    is_valid = ground_control.blockchain.is_chain_valid()
    print(f"  Total Blocks: {len(ground_control.blockchain.chain)}")
    print(f"  Blockchain Valid: {'YES [OK]' if is_valid else 'NO [FAIL]'}")
    
    # Satellite status
    satellite.display_status()
    
    return success_count == len(test_commands)

def test_security_scenarios():
    """Test security scenarios"""
    print_section("TEST 5: SECURITY SCENARIOS")
    
    print("\n[INIT] Setting up test environment...")
    ground_control = GroundControl()
    ground_control.auth_system.current_user = "admin"
    
    satellite = SatelliteSimulation(
        ground_control.get_shared_key(),
        ground_control.get_blockchain()
    )
    
    # Scenario 1: Valid command
    print("\n[SCENARIO 1] Testing valid command...")
    valid_cmd = "VALID_COMMAND"
    encrypted = ground_control.encryption_system.encrypt_command(valid_cmd)
    block = ground_control.blockchain.add_block(valid_cmd, "admin")
    result1 = satellite.receive_and_verify_command(encrypted, block.hash)
    print(f"[RESULT] Valid command: {'[OK] ACCEPTED' if result1 else '[X] REJECTED'}")
    
    # Scenario 2: Fake command (not in blockchain)
    print("\n[SCENARIO 2] Testing unauthorized command (not in blockchain)...")
    fake_cmd = ground_control.encryption_system.encrypt_command("FAKE_COMMAND")
    fake_hash = "0" * 64
    result2 = satellite.receive_and_verify_command(fake_cmd, fake_hash)
    print(f"[RESULT] Fake command: {'[X] ACCEPTED (SECURITY BREACH!)' if result2 else '[OK] REJECTED'}")
    
    # Scenario 3: Hash mismatch
    print("\n[SCENARIO 3] Testing tampered command (hash mismatch)...")
    tampered_cmd = "TAMPERED_COMMAND"
    encrypted_tampered = ground_control.encryption_system.encrypt_command(tampered_cmd)
    block_tampered = ground_control.blockchain.add_block(tampered_cmd, "admin")
    wrong_hash = "a" * 64
    result3 = satellite.receive_and_verify_command(encrypted_tampered, wrong_hash)
    print(f"[RESULT] Tampered command: {'[X] ACCEPTED (SECURITY BREACH!)' if result3 else '[OK] REJECTED'}")
    
    # Security test summary
    print("\n" + "-"*70)
    print("SECURITY TEST SUMMARY")
    print("-"*70)
    print(f"Valid Command Test: {'[OK] PASS' if result1 else '[X] FAIL'}")
    print(f"Unauthorized Command Test: {'[OK] PASS' if not result2 else '[X] FAIL'}")
    print(f"Tampered Command Test: {'[OK] PASS' if not result3 else '[X] FAIL'}")
    
    all_passed = result1 and not result2 and not result3
    print(f"\nOverall Security: {'[OK] ALL TESTS PASSED' if all_passed else '[X] SOME TESTS FAILED'}")
    
    return all_passed

def main():
    """Main test function"""
    print("\n")
    print("+" + "="*68 + "+")
    print("|" + " "*68 + "|")
    print("|" + "  BLOCKCHAIN-BASED SECURE COMMAND VERIFICATION SYSTEM".center(68) + "|")
    print("|" + "  AUTOMATED TEST SUITE".center(68) + "|")
    print("|" + " "*68 + "|")
    print("+" + "="*68 + "+")
    
    start_time = time.time()
    
    # Test 1: Blockchain
    test_blockchain()
    time.sleep(1)
    
    # Test 2: Authentication
    test_authentication()
    time.sleep(1)
    
    # Test 3: Encryption
    test_encryption()
    time.sleep(1)
    
    # Test 4: Integrated System
    integration_passed = test_integrated_system()
    time.sleep(1)
    
    # Test 5: Security Scenarios
    security_passed = test_security_scenarios()
    
    # Final Report
    elapsed_time = time.time() - start_time
    
    print_section("FINAL TEST REPORT")
    
    print(f"\nTotal Test Duration: {elapsed_time:.2f} seconds")
    print(f"Integration Test: {'[OK] PASSED' if integration_passed else '[X] FAILED'}")
    print(f"Security Test: {'[OK] PASSED' if security_passed else '[X] FAILED'}")
    
    if integration_passed and security_passed:
        print("\n" + "*** " * 20)
        print("\n  ALL TESTS PASSED SUCCESSFULLY!")
        print("  System is ready for demonstration.")
        print("\n" + "*** " * 20)
    else:
        print("\n[WARNING] SOME TESTS FAILED - Please review the results above.")
    
    print("\n" + "="*70)
    print("  Test suite completed.")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()
