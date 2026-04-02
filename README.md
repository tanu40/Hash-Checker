# 🔐 File Hash Checker Tool

## 📌 Overview

The **File Hash Checker Tool** is a Python-based cybersecurity utility designed to generate and verify cryptographic hashes of files. It helps ensure **data integrity** by detecting unauthorized modifications or tampering.

This tool supports multiple hashing algorithms and is useful for security analysts, developers, and students working on integrity validation.

---

## 🚀 Features

* ✅ Generate file hashes (MD5, SHA-1, SHA-256)
* ✅ Verify file integrity using known hash values
* ✅ Detect file tampering (match/mismatch)
* ✅ Lightweight and easy-to-use CLI tool
* ✅ Supports large files with efficient chunk processing

---

## 🧠 How It Works

The tool reads a file in binary format and computes its hash using selected algorithms.
It then compares the computed hash with the expected hash value to determine file integrity.

---

## 🛠️ Technologies Used

* Python
* hashlib (built-in library)
* Command Line Interface (CLI)

---

## 📂 Project Structure

```
hash-checker/
│── hash_checker.py
│── README.md
│── .gitignore
```

---

## ▶️ Usage

### 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/hash-checker.git
cd hash-checker
```

### 2️⃣ Run the Tool

```
python hash_checker.py
```

---

## 📊 Example

### Generate Hash

```
🔐 HASH CHECKER TOOL
1. Generate Hash
2. Verify Hash

Enter choice: 1
Enter file path: test.txt
Choose algorithm: sha256

✅ SHA256 Hash: a3f5d6...
```

### Verify Hash

```
Enter choice: 2
Enter file path: test.txt
Enter expected hash: a3f5d6...

✅ File Integrity Verified (MATCH)
```

---

## 🔐 Use Cases

* File integrity verification
* Malware analysis (hash comparison)
* Digital forensics
* Secure file distribution validation



---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👤 Author

Tanushka Kumbhar


---
