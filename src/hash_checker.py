import hashlib
import os

def calculate_hash(file_path, algorithm='sha256'):
    hash_func = getattr(hashlib, algorithm)()
    
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(4096):
                hash_func.update(chunk)
        return hash_func.hexdigest()
    except FileNotFoundError:
        return None

def verify_hash(file_path, expected_hash, algorithm='sha256'):
    calculated_hash = calculate_hash(file_path, algorithm)
    
    if calculated_hash is None:
        print("❌ File not found!")
        return
    
    print(f"\n🔍 Calculated Hash ({algorithm.upper()}): {calculated_hash}")
    print(f"📌 Expected Hash: {expected_hash}")
    
    if calculated_hash == expected_hash:
        print("✅ File Integrity Verified (MATCH)")
    else:
        print("❌ File Tampered (MISMATCH)")

def main():
    print("🔐 HASH CHECKER TOOL")
    print("1. Generate Hash")
    print("2. Verify Hash")
    
    choice = input("Enter choice: ")
    
    file_path = input("Enter file path: ")
    
    if not os.path.exists(file_path):
        print("❌ File does not exist!")
        return
    
    algo = input("Choose algorithm (md5/sha1/sha256): ").lower()
    
    if choice == '1':
        hash_value = calculate_hash(file_path, algo)
        print(f"\n✅ {algo.upper()} Hash: {hash_value}")
    
    elif choice == '2':
        expected = input("Enter expected hash: ")
        verify_hash(file_path, expected, algo)
    
    else:
        print("❌ Invalid choice")

if __name__ == "__main__":
    main()