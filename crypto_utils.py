"""
crypto_utils.py
----------------
Handles all encryption and decryption logic using the 'cryptography' library's
Fernet implementation, which is built on AES-128 (CBC mode) + HMAC-SHA256
for authenticated encryption. This is a real, secure symmetric encryption
scheme used in production systems — not a toy cipher.

No paid APIs are used. Everything runs 100% locally/offline.
"""

import os
from cryptography.fernet import Fernet, InvalidToken  # Fernet = AES-based encryption wrapper

# Name of the file where the AES key will be stored locally
KEY_FILE = "secret.key"


def generate_key() -> bytes:
    """
    Generates a brand-new random 32-byte AES key (Fernet key) and
    saves it to a local file (secret.key) so it can be reused later.

    Returns:
        bytes: the newly generated key
    """
    key = Fernet.generate_key()          # Creates a cryptographically secure random key
    with open(KEY_FILE, "wb") as key_file:  # "wb" = write binary, since keys are bytes
        key_file.write(key)              # Save the key to disk for future use
    return key


def load_key() -> bytes:
    """
    Loads the existing AES key from secret.key.
    If the file doesn't exist, raises a clear error instead of crashing.

    Returns:
        bytes: the loaded key

    Raises:
        FileNotFoundError: if no key has been generated yet
    """
    if not os.path.exists(KEY_FILE):
        # Give the user a helpful, specific error instead of a generic traceback
        raise FileNotFoundError(
            "No encryption key found. Please click 'Generate New Key' first."
        )
    with open(KEY_FILE, "rb") as key_file:  # "rb" = read binary
        return key_file.read()


def get_cipher() -> Fernet:
    """
    Loads the key and returns a ready-to-use Fernet cipher object.

    Returns:
        Fernet: cipher object used for encrypt()/decrypt()
    """
    key = load_key()
    return Fernet(key)  # Fernet object internally handles AES + HMAC operations


def encrypt_text(plain_text: str) -> str:
    """
    Encrypts a plain text string and returns the result as a string
    (so it can be displayed / copied / saved easily).

    Args:
        plain_text (str): the text typed by the user

    Returns:
        str: the encrypted text (Fernet token)

    Raises:
        ValueError: if the input text is empty
        FileNotFoundError: if no key exists yet
    """
    if not plain_text.strip():
        raise ValueError("Please enter some text to encrypt.")

    cipher = get_cipher()
    # Fernet works on bytes, so we encode the string to bytes first (UTF-8)
    encrypted_bytes = cipher.encrypt(plain_text.encode("utf-8"))
    # Decode back to a normal string (Fernet tokens are URL-safe base64 text)
    return encrypted_bytes.decode("utf-8")


def decrypt_text(encrypted_text: str) -> str:
    """
    Decrypts a Fernet-encrypted string back into the original plain text.

    Args:
        encrypted_text (str): the encrypted token produced by encrypt_text()

    Returns:
        str: the original decrypted text

    Raises:
        ValueError: if the input is empty
        InvalidToken: if the text is corrupted, tampered with, or the wrong key is used
        FileNotFoundError: if no key exists yet
    """
    if not encrypted_text.strip():
        raise ValueError("Please enter some encrypted text to decrypt.")

    cipher = get_cipher()
    try:
        decrypted_bytes = cipher.decrypt(encrypted_text.encode("utf-8"))
        return decrypted_bytes.decode("utf-8")
    except InvalidToken:
        # This happens if the ciphertext is invalid, corrupted, or the key doesn't match
        raise InvalidToken(
            "Decryption failed. The text is invalid, corrupted, or was "
            "encrypted with a different key."
        )