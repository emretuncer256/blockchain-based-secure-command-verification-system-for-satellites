from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64

class EncryptionSystem:
    """AES encryption system"""
    def __init__(self, key=None):
        # 256-bit AES key (32 byte)
        if key is None:
            self.key = get_random_bytes(32)
        else:
            self.key = key
        
        print("[ENCRYPTION] AES-256 encryption system initialized.")
    
    def encrypt_command(self, command):
        """Encrypt a command"""
        try:
            # Generate AES cipher (CBC mode)
            cipher = AES.new(self.key, AES.MODE_CBC)
            
            # Convert the command to a byte and add padding
            command_bytes = command.encode('utf-8')
            padded_command = pad(command_bytes, AES.block_size)
            
            # Encrypt the padded command
            ciphertext = cipher.encrypt(padded_command)
            
            # Combine IV and ciphertext for storage/transmission
            encrypted_data = cipher.iv + ciphertext
            
            # Base64 encode the result for easier handling
            encrypted_base64 = base64.b64encode(encrypted_data).decode('utf-8')
            
            print(f"[ENCRYPTION] Command encrypted successfully.")
            return encrypted_base64
        
        except Exception as e:
            print(f"[ERROR] Encryption failed: {e}")
            return None
    
    def decrypt_command(self, encrypted_command):
        """Decrypt a command"""
        try:
            # Base64 decode the encrypted command
            encrypted_data = base64.b64decode(encrypted_command.encode('utf-8'))
            
            # Extract IV and ciphertext 
            iv = encrypted_data[:16]
            ciphertext = encrypted_data[16:]
            
            # Create AES cipher for decryption
            cipher = AES.new(self.key, AES.MODE_CBC, iv)
            
            # Decryption
            decrypted_padded = cipher.decrypt(ciphertext)
            
            # Remove padding
            decrypted_command = unpad(decrypted_padded, AES.block_size).decode('utf-8')
            
            print(f"[DECRYPTION] Command decrypted successfully.")
            return decrypted_command
        
        except Exception as e:
            print(f"[ERROR] Decryption failed: {e}")
            return None
    
    def get_key(self):
        """Get the current encryption key"""
        return self.key
    
    def set_key(self, key):
        """Set a new encryption key"""
        if len(key) == 32:  # 256-bit
            self.key = key
            print("[ENCRYPTION] Encryption key updated.")
        else:
            print("[ERROR] Key must be 32 bytes (256 bits).")
