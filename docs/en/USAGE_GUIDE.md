# Blockchain-Based Secure Command Verification System
# Usage Guide

## Quick Start

### 1. Installation

```bash
# Install required library
pip install pycryptodome
```

### 2. Running the System

#### Option A: Main Program (Recommended)
```bash
python main.py
```

From the main menu:
- **1**: Ground Station Control (send commands)
- **2**: Satellite Simulation
- **3**: Automated Test (Demo)
- **4**: System Information
- **5**: Exit

#### Option B: Automated Test
```bash
python demo_test.py
```
Automatically tests all system features.

#### Option C: Ground Station Only
```bash
python ground_control.py
```

### 3. Login Credentials

Default users:

| Username  | Password   | Role      |
|-----------|------------|-----------|
| admin     | admin123   | Admin     |
| operator1 | op123      | Operator  |
| operator2 | op456      | Operator  |
| emre      | beykoz2024 | Student   |

### 4. Sample Commands

Example commands to send to satellite:

```
ROTATE_ANTENNA_45_DEGREES
CAPTURE_IMAGE_SECTOR_A
TRANSMIT_DATA_PACKAGE_1
ADJUST_ORBIT_ALTITUDE_500KM
ACTIVATE_SOLAR_PANELS
CALIBRATE_SENSORS
DOWNLOAD_TELEMETRY_DATA
SWITCH_TO_BACKUP_SYSTEM
```

## Detailed Usage

### Ground Station Operations

1. **Logging In**
   - Enter username and password
   - Maximum 3 login attempts

2. **Sending Commands**
   - Select "1. Send Command to Satellite" from main menu
   - Type your command
   - System automatically:
     * Encrypts command with AES-256
     * Adds new block to blockchain
     * Transmits to satellite

3. **Viewing Blockchain**
   - Select "2. View Blockchain Ledger" from main menu
   - View complete command history

4. **Integrity Verification**
   - Select "3. Verify Blockchain Integrity" from main menu
   - Check if blockchain has been tampered with

### Test Scenarios

Demo test (`demo_test.py`) includes 5 different tests:

1. **Blockchain Test**: Block creation and chain integrity
2. **Authentication Test**: User login validation
3. **Encryption Test**: AES encryption/decryption
4. **Integrated System Test**: End-to-end command transmission
5. **Security Test**: Unauthorized access and tampering detection

## Security Features

### 1. Authentication
- SHA-256 password hashing
- Maximum 3 login attempts
- Secure password input (hidden)

### 2. Encryption
- AES-256 bit encryption
- CBC mode
- Random IV (Initialization Vector)
- Base64 encoding

### 3. Blockchain Validation
- SHA-256 hash chaining
- Tampering detection
- Integrity verification
- Audit trail

### 4. Security Scenarios

#### Scenario 1: Valid Command
```
✓ User logs in
✓ Command encrypted
✓ Added to blockchain
✓ Satellite verifies and executes
```

#### Scenario 2: Unauthorized Command
```
✗ Command not found in blockchain
✗ Satellite rejects
✗ Security log created
```

#### Scenario 3: Modified Command
```
✗ Hash mismatch detected
✗ Satellite rejects
✗ Security log created
```

## Project Structure

```
Project/
│
├── blockchain.py          # Blockchain implementation
│   ├── Block class        # Single block
│   └── Blockchain class   # Chain management
│
├── authentication.py      # Authentication
│   └── AuthenticationSystem class
│
├── encryption.py          # Encryption
│   └── EncryptionSystem class
│
├── ground_control.py      # Ground station
│   └── GroundControl class
│
├── satellite.py           # Satellite simulation
│   └── SatelliteSimulation class
│
├── main.py               # Main program
├── demo_test.py          # Automated test
├── README.md             # Documentation
├── USAGE_GUIDE.md        # This file
└── requirements.txt      # Dependencies
```

## Performance Metrics

Test results from demo_test.py:

- **Total Test Time**: ~9 seconds
- **Success Rate**: 100%
- **Encryption Time**: <1 ms
- **Verification Time**: <1 ms
- **Block Addition**: Instant

## Frequently Asked Questions

### Q: Can I connect to a real satellite?
A: No, this is a simulation project. It is for educational purposes.

### Q: Is the blockchain real?
A: Yes, it is a simplified blockchain implementation. No consensus mechanism.

### Q: Is the encryption secure?
A: AES-256 is industry standard, but this project is for educational purposes.

### Q: Can I add new users?
A: Yes, add them to the `users` dictionary in `authentication.py`.

### Q: Can I reset the blockchain?
A: Yes, restart the program. Blockchain is memory-based.

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'Crypto'"
**Solution**: 
```bash
pip install pycryptodome
```

### Issue: "UnicodeEncodeError"
**Solution**: Windows terminal encoding issue. `demo_test.py` supports UTF-8.

### Issue: Cannot login
**Solution**: Use default credentials (admin/admin123)

### Issue: Blockchain reports invalid
**Solution**: This is not a normal error. Check if code was modified.

## Contact and Support

Project Team:
- Emre Tuncer (Lead): emretuncer@ogrenci.beykoz.edu.tr
- Damla Çakcı: damlacakci@ogrenci.beykoz.edu.tr
- Mehmet Emre Çelik: mehmetemrecelik@ogrenci.beykoz.edu.tr
- Mehmet Efe Yabacıoğlu: mehmetefeyabacioglu@ogrenci.beykoz.edu.tr
- Umut Fatih Bozkurt: umutfatihbozkurt@ogrenci.beykoz.edu.tr

Course: CME0147 Information Systems Security
Institution: Beykoz University
Year: 2024

## License

This project was developed for educational purposes.

