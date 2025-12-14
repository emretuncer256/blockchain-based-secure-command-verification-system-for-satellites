# Blockchain-Based Secure Command Verification System for Satellites

## About the Project

This project is a satellite command verification system developed as part of the CME0147 Information Systems Security course. It uses blockchain technology to ensure secure verification of commands sent from the ground station to the satellite.

## Features

- **User Authentication**: Secure password verification with SHA-256 hash
- **AES-256 Encryption**: Command encryption in CBC mode for secure transmission
- **Blockchain Verification**: Blockchain structure to maintain command integrity
- **Unauthorized Access Detection**: Detection of fake or modified commands
- **Audit Trail**: Transparent and immutable record of all commands

## System Requirements

### Hardware
- Standard PC or Laptop
- Recommended: 8GB RAM, multi-core processor

### Software
- Python 3.7 or higher
- Required libraries:
  - `pycryptodome` (for encryption)
  - `hashlib` (for hash operations - included with Python)
  - `getpass` (for secure password input - included with Python)

## Installation

1. Ensure Python is installed:
```bash
python --version
```

2. Install the required library:
```bash
pip install pycryptodome
```

3. Download or clone the project

## Usage

### 1. Running the Main Program

```bash
python main.py
```

You can use the following options from the main menu:
- **1**: Start Ground Control Station
- **2**: Start Satellite Simulation
- **3**: Run Integrated Test
- **4**: View System Information
- **5**: Exit

### 2. Ground Station Usage

```bash
python ground_control.py
```

Default users:
- Username: `admin` | Password: `admin123`
- Username: `operator1` | Password: `op123`
- Username: `operator2` | Password: `op456`
- Username: `emre` | Password: `beykoz2024`

### 3. Test Scenario

To run automatic tests, select "3. Run Integrated Test" from main.py.

## Project Structure

```
Project/
│
├── blockchain.py          # Blockchain implementation
├── authentication.py      # User authentication system
├── encryption.py          # AES encryption module
├── ground_control.py      # Ground station interface
├── satellite.py           # Satellite simulation
├── main.py               # Main program
└── README.md             # This file
```

## Module Descriptions

### blockchain.py
- `Block` class: Represents each block in the blockchain
- `Blockchain` class: Manages the command chain
- Block connections with SHA-256 hash
- Chain integrity verification

### authentication.py
- User login system
- Password hashing with SHA-256
- Maximum 3 login attempts
- User management

### encryption.py
- AES-256 encryption (CBC mode)
- Command encryption and decryption
- Data transport with Base64 encoding

### ground_control.py
- User interface
- Command transmission
- Blockchain management
- Command history

### satellite.py
- Command reception and verification
- Decryption
- Blockchain validation
- Security event logging

## Security Features

1. **Authentication**: Only authorized users can send commands
2. **Encryption**: All commands are encrypted with AES-256
3. **Integrity Control**: Command modification is detected via blockchain
4. **Audit Trail**: All operations are recorded
5. **Unauthorized Access Detection**: Fake commands are rejected

## Test Scenarios

The system includes the following test scenarios:

1. **Normal Command Test**: Successful execution of a valid command
2. **Unauthorized Command Test**: Rejection of a command not in blockchain
3. **Modified Command Test**: Hash mismatch detection
4. **Blockchain Integrity Test**: Chain validity verification

## Example Usage

```python
# Sending command from ground station
1. Log in (admin/admin123)
2. Select "Send Command to Satellite"
3. Enter command: "ROTATE_ANTENNA_45_DEGREES"
4. Command is encrypted and added to blockchain
5. Satellite verifies and executes the command
```

## Limitations

- System is simulation-based, not connected to real satellite hardware
- Blockchain is simplified without full distributed consensus model
- Encryption and authentication mechanisms are at a basic level
- Not optimized for real-time high performance

## Development Model

The project was developed using the **Incremental Software Development Model**:
1. Blockchain creation and block linking
2. User authentication system
3. Encryption module
4. Satellite-side command verification
5. Simulation testing and security validation

## Contributors

- Emre Tuncer (2104010012)
- Damla Çakcı (2104010006)
- Mehmet Emre Çelik (2104010020)
- Mehmet Efe Yabacıoğlu (2104010040)
- Umut Fatih Bozkurt (2104010062)

## License

This project was developed for educational purposes.
CME0147 Information Systems Security Course Project
Beykoz University - 2025

## Contact

Project Lead: emretuncer@ogrenci.beykoz.edu.tr
