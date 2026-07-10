<div align="center">

# 🔐 Text Encryption Tool

A GUI-based **Text Encryption and Decryption Tool** built with **Python**, **Tkinter**, and **Cryptography (Fernet AES Encryption)**.

Developed as part of the **Pinnacle Labs Cybersecurity Internship**.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green)
![Cryptography](https://img.shields.io/badge/Security-Fernet-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

</div>

---

A beginner-friendly, GUI-based cybersecurity project built with **Python 3** and **Tkinter**, developed as part of the **Pinnacle Labs Cybersecurity Internship**.

This application allows users to **encrypt and decrypt text securely** using the industry-standard **Fernet (AES-128-CBC + HMAC-SHA256)** implementation from Python's `cryptography` library. It provides a clean graphical interface for protecting sensitive text with strong cryptographic security instead of insecure educational algorithms like Caesar Cipher or XOR.

---

# 📌 Features

- 🔑 Generate a secure encryption key with one click
- 🔒 Encrypt plain text into a secure encrypted token
- 🔓 Decrypt encrypted text back to its original form
- 📋 Copy encrypted/decrypted output to clipboard
- 🎨 Modern Dark-Themed Tkinter GUI
- 🧹 Clear button to reset the application
- 🛡 Proper error handling
- 💻 Completely offline application
- 🧩 Modular project structure

---

# 🧠 How the Encryption Works

This project uses the **Fernet** class from Python's **Cryptography** library.

- Fernet uses **AES-128 in CBC mode** for encryption.
- It uses **HMAC-SHA256** to verify data integrity.
- A secure encryption key is generated using `Fernet.generate_key()`.
- The key is stored in `secret.key`.
- The **same key** is required to decrypt encrypted text.

> ⚠️ **Important:** Never upload or share your `secret.key` file publicly. Anyone with this key can decrypt your encrypted text.

---

# 🛠 Technologies Used

- Python 3
- Tkinter
- Cryptography (Fernet)
- File Handling
- Object-Oriented Programming (OOP)

---

# 📁 Project Structure

```text
TextEncryptionTool/
│
├── screenshots/
│   ├── home.png
│   ├── key-generated.png
│   ├── encrypt.png
│   └── decrypt.png
│
├── main.py
├── gui.py
├── crypto_utils.py
├── requirements.txt
├── README.md
├── .gitignore
└── secret.key (Auto Generated)
```

---

# 📂 File Description

| File | Description |
|------|-------------|
| `main.py` | Entry point of the application |
| `gui.py` | Contains the Tkinter graphical user interface |
| `crypto_utils.py` | Handles encryption, decryption and key generation |
| `requirements.txt` | Required Python packages |
| `README.md` | Project documentation |
| `secret.key` | Auto-generated encryption key |

---

# 📸 Screenshots

## Main GUI

![Main GUI](screenshots/home.png)

---

## Encryption Key Generated

![Key Generated](screenshots/key-generated.png)

---

## Encrypt Text

![Encrypt](screenshots/encrypt.png)

---

## Decrypt Text

![Decrypt](screenshots/decrypt.png)

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/saloni-29-01/TextEncryptionTool.git
```

## 2. Open Project Folder

```bash
cd TextEncryptionTool
```

## 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 4. Run the Project

```bash
python main.py
```

---

# 🚀 How to Use

1. Launch the application.
2. Click **Generate New Key**.
3. Enter the text you want to encrypt.
4. Click **Encrypt**.
5. Copy the encrypted token if needed.
6. Paste the encrypted text.
7. Click **Decrypt**.
8. The original text will be restored successfully.

---

# 🧪 Sample Output

### Encryption

**Input**

```
Hello World
```

**Output**

```
gAAAAABoXXXXXXXXXXXXXX...
```

---

### Decryption

**Input**

```
gAAAAABoXXXXXXXXXXXXXX...
```

**Output**

```
Hello World
```

---

# 🔒 Security Notes

- Uses industry-standard AES encryption through Fernet.
- Each installation generates its own unique encryption key.
- Without the correct `secret.key`, encrypted text cannot be recovered.
- HMAC authentication detects tampered encrypted data.
- Designed for educational purposes as part of a cybersecurity internship.

---

# 👩‍💻 Author

**Saloni Kumari**

- 🎓 B.Tech – Computer Science & Information Technology
- 🏫 C.V. Raman Global University, Bhubaneswar
- 💼 Cybersecurity Intern – Pinnacle Labs

### GitHub

https://github.com/saloni-29-01

---

# ⭐ Support

If you found this project helpful, consider giving it a **⭐ Star** on GitHub.

---

# 📄 License

This project is open-source and intended for educational purposes.