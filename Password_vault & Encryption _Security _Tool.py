from cryptography.fernet import Fernet
import json
from getpass import getpass

VAULT_FILE = "vault.json"

def load_vault():
    try:
        with open(VAULT_FILE, 'r') as f:
            return json.load(f)
    except:
        return {}

def save_vault(vault):
    with open(VAULT_FILE, 'w') as f:
        json.dump(vault, f, indent=4)

def add_password(key, service, username, password):
    vault = load_vault()
    encrypted_pw = key.encrypt(password.encode()).decode()
    vault[service] = {"username": username, "password": encrypted_pw}
    save_vault(vault)

def get_password(key, service):
    vault = load_vault()
    if service in vault:
        data = vault[service]
        decrypted = key.decrypt(data['password'].encode()).decode()
        return data['username'], decrypted
    return None

if __name__ == "__main__":
    master = getpass("Enter master password: ")
    key = Fernet(Fernet.generate_key())

    choice = input("Add or Retrieve (a/r): ").lower()
    
    if choice == 'a':
        service = input("Service: ")
        username = input("Username: ")
        pwd = getpass("Password: ")
        add_password(key, service, username, pwd)
        print("Saved!")
    
    elif choice == 'r':
        service = input("Service: ")
        cred = get_password(key, service)
        if cred:
            print(f"Username: {cred[0]}, Password: {cred[1]}")
        else:
            print("Not found!")
