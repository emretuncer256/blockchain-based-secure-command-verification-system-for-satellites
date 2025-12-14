import hashlib
import getpass

class AuthenticationSystem:
    """User authentication system"""
    def __init__(self):
        # Simple user database (use database in real projects)
        self.users = {
            "admin": self._hash_password("admin123"),
            "operator1": self._hash_password("op123"),
            "operator2": self._hash_password("op456"),
            "emre": self._hash_password("beykoz2024")
        }
        self.current_user = None
    
    def _hash_password(self, password):
        """Hash password (for security)"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def login(self):
        """User login"""
        print("\n" + "="*60)
        print("GROUND CONTROL AUTHENTICATION SYSTEM")
        print("="*60)
        
        max_attempts = 3
        attempts = 0
        
        while attempts < max_attempts:
            username = input("Username: ").strip()
            password = getpass.getpass("Password: ")
            
            if self.authenticate(username, password):
                self.current_user = username
                print(f"\n[SUCCESS] Welcome, {username}!")
                print(f"[INFO] Authentication successful at {self._get_timestamp()}")
                return True
            else:
                attempts += 1
                remaining = max_attempts - attempts
                if remaining > 0:
                    print(f"[ERROR] Invalid credentials. {remaining} attempt(s) remaining.\n")
                else:
                    print("[ERROR] Maximum login attempts exceeded. Access denied.")
                    return False
        
        return False
    
    def authenticate(self, username, password):
        """Verify username and password"""
        if username in self.users:
            hashed_password = self._hash_password(password)
            return self.users[username] == hashed_password
        return False
    
    def logout(self):
        """User logout"""
        if self.current_user:
            print(f"[INFO] User {self.current_user} logged out.")
            self.current_user = None
    
    def is_authenticated(self):
        """Check if user is logged in"""
        return self.current_user is not None
    
    def get_current_user(self):
        """Get current active user"""
        return self.current_user
    
    def _get_timestamp(self):
        """Get timestamp"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def add_user(self, username, password):
        """Add new user (admin function)"""
        if username not in self.users:
            self.users[username] = self._hash_password(password)
            print(f"[SUCCESS] User '{username}' added to the system.")
            return True
        else:
            print(f"[ERROR] User '{username}' already exists.")
            return False
