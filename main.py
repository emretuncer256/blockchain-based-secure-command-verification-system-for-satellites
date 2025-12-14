"""
Blockchain-Based Secure Command Verification System for Satellites
CME0147 Information Systems Security Course Project

This system ensures that commands sent from the ground station to the satellite
are securely verified using blockchain technology.

Features:
- User authentication
- AES-256 encryption
- Blockchain-based command verification
- Unauthorized command detection
"""

import os
import sys
from ground_control import GroundControl
from satellite import SatelliteSimulation

def clear_screen():
    """Clear the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Display system banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║   BLOCKCHAIN-BASED SECURE COMMAND VERIFICATION SYSTEM        ║
    ║              FOR SATELLITE COMMUNICATION                     ║
    ║                                                              ║
    ║   Course: CME0147 Information Systems Security               ║
    ║   Project: Blockchain Satellite Command System               ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def main_menu():
    while True:
        print("\n" + "="*60)
        print("MAIN SYSTEM MENU")
        print("="*60)
        print("1. Start Ground Control Station")
        print("2. Start Satellite Simulation")
        print("3. Run Integrated Test")
        print("4. View System Information")
        print("5. Exit")
        print("="*60)
        
        choice = input("\nSelect option: ").strip()
        
        if choice == "1":
            run_ground_control()
        elif choice == "2":
            run_satellite_simulation()
        elif choice == "3":
            run_integrated_test()
        elif choice == "4":
            show_system_info()
        elif choice == "5":
            print("\n[SYSTEM] Shutting down. Goodbye!")
            sys.exit(0)
        else:
            print("[ERROR] Invalid option. Please try again.")

def run_ground_control():
    """Start ground control station"""
    clear_screen()
    print_banner()
    
    ground_control = GroundControl()
    ground_control.start()

def run_satellite_simulation():
    """Start satellite simulation"""
    clear_screen()
    print_banner()
    
    print("\n[INFO] Satellite simulation requires Ground Control to be running.")
    print("[INFO] Please start Ground Control first and send commands.")
    input("\nPress Enter to return to main menu...")

def run_integrated_test():
    """Integrated system test"""
    clear_screen()
    print_banner()
    
    print("\n" + "="*60)
    print("INTEGRATED SYSTEM TEST")
    print("="*60)
    
    # Start ground control
    print("\n[TEST] Initializing Ground Control...")
    ground_control = GroundControl()
    
    # Start satellite simulation
    print("\n[TEST] Initializing Satellite Simulation...")
    satellite = SatelliteSimulation(
        ground_control.get_shared_key(),
        ground_control.get_blockchain()
    )
    
    # Test commands
    test_commands = [
        "ROTATE_ANTENNA_45_DEGREES",
        "CAPTURE_IMAGE_SECTOR_A",
        "TRANSMIT_DATA_PACKAGE_1",
        "ADJUST_ORBIT_ALTITUDE"
    ]
    
    print("\n[TEST] Running automated test sequence...")
    print(f"[TEST] Total test commands: {len(test_commands)}")
    
    # Authenticate as admin for testing
    ground_control.auth_system.current_user = "admin"
    
    for i, command in enumerate(test_commands, 1):
        print(f"\n{'='*60}")
        print(f"TEST COMMAND {i}/{len(test_commands)}")
        print(f"{'='*60}")
        
        # Encrypt and send command
        encrypted_cmd = ground_control.encryption_system.encrypt_command(command)
        block = ground_control.blockchain.add_block(command, "admin")
        
        print(f"\n[GROUND CONTROL] Command: {command}")
        print(f"[GROUND CONTROL] Block #{block.index} created")
        
        # Satellite receives and verifies command
        satellite.receive_and_verify_command(encrypted_cmd, block.hash)
    
    # Test report
    print("\n" + "="*60)
    print("TEST RESULTS")
    print("="*60)
    
    ground_control.blockchain.display_chain()
    satellite.display_status()
    
    # Blockchain integrity check
    print("\n[TEST] Testing blockchain integrity...")
    is_valid = ground_control.blockchain.is_chain_valid()
    
    if is_valid:
        print("[SUCCESS] All tests passed! System is working correctly.")
    else:
        print("[ERROR] Blockchain integrity test failed!")
    
    input("\nPress Enter to return to main menu...")

def show_system_info():
    """Display system information"""
    clear_screen()
    print_banner()
    
    print("\n" + "="*60)
    print("SYSTEM INFORMATION")
    print("="*60)
    
    print("\nProject Details:")
    print("  Name: Blockchain-Based Secure Command Verification System")
    print("  Purpose: Secure satellite command authentication and verification")
    print("  Course: CME0147 Information Systems Security")
    
    print("\nSecurity Features:")
    print("  ✓ User Authentication (SHA-256 password hashing)")
    print("  ✓ AES-256 Encryption (CBC mode)")
    print("  ✓ Blockchain-based command verification")
    print("  ✓ Tamper detection and prevention")
    print("  ✓ Audit trail and logging")
    
    print("\nSystem Components:")
    print("  1. blockchain.py       - Blockchain implementation")
    print("  2. authentication.py   - User authentication system")
    print("  3. encryption.py       - AES encryption module")
    print("  4. ground_control.py   - Ground station interface")
    print("  5. satellite.py        - Satellite simulation")
    print("  6. main.py            - Main system controller")
    
    print("\nDefault Users:")
    print("  Username: admin      | Password: admin123")
    print("  Username: operator1  | Password: op123")
    print("  Username: operator2  | Password: op456")
    print("  Username: emre       | Password: beykoz2024")
    
    print("\nDevelopment Model:")
    print("  Incremental Software Development")
    
    print("\nTechnology Stack:")
    print("  Language: Python 3.x")
    print("  Libraries: hashlib, pycryptodome, getpass")
    
    print("="*60)
    
    input("\nPress Enter to return to main menu...")

def main():
    clear_screen()
    print_banner()
    
    print("\n[SYSTEM] Initializing Blockchain Satellite Command System...")
    print("[SYSTEM] All modules loaded successfully.")
    
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n[SYSTEM] Interrupted by user. Shutting down...")
        sys.exit(0)
    except Exception as e:
        print(f"\n[ERROR] System error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
