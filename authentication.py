import os
import json
import hashlib
class Auth:
    def __init__(self, credentials_file="credentials.json", users_file="users.json"):
        self.credentials_file = credentials_file
        self.users_file = users_file
    
    def load_json(self, filename):
        """Load JSON file, return empty dict if not exists"""
        if os.path.exists(filename):
            try:
                with open(filename, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_json(self, filename, data):
        """Save data to JSON file"""
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)
    
    def hash_password(self, password):
        """Hash password for security"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_admin_credentials(self, username, password):
        """Verify admin credentials against credentials.json"""
        credentials = self.load_json(self.credentials_file)
        admin = credentials.get("admin", {})
        
        if admin.get("username") == username and admin.get("password") == password:
            return True
        return False
    
    def verify_user_credentials(self, username, password):
        """Verify user credentials"""
        users = self.load_json(self.users_file)
        
        if username not in users:
            return False
        
        if users[username]["password"] == self.hash_password(password):
            return True
        return False
    
    def register_user(self, username, password):
        """Register a new user"""
        users = self.load_json(self.users_file)
        
        if username in users:
            return False, "Username already exists!"
        
        users[username] = {
            "username": username,
            "password": self.hash_password(password)
        }
        
        self.save_json(self.users_file, users)
        return True, "Registration successful!"