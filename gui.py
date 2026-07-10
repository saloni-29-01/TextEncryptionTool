"""
gui.py
------
Builds a modern-looking Tkinter GUI for the Text Encryption Tool.
Uses ttk (themed widgets) with a custom color palette and fonts
to avoid the "default ugly Tkinter" look.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import crypto_utils  # our encryption logic module

# ---------- COLOR PALETTE (modern dark theme) ----------
BG_COLOR = "#1e1e2f"        # main background
CARD_COLOR = "#2a2a40"      # panel/card background
ACCENT_COLOR = "#7c5cff"    # buttons / highlights (purple accent)
ACCENT_HOVER = "#9b81ff"    # button hover color
TEXT_COLOR = "#f2f2f2"      # main text color
SUBTEXT_COLOR = "#a0a0b8"   # secondary/help text
FONT_NAME = "Segoe UI"      # clean modern font (falls back gracefully on other OS)


class TextEncryptionApp:
    """
    Main application class. Encapsulates the entire GUI so state
    (like widget references) is organized neatly inside one object.
    """

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("🔐 Text Encryption Tool | Fernet AES-128")
        self.root.geometry("600x650")          # window size
        self.root.configure(bg=BG_COLOR)       # window background
        self.root.resizable(False, False)      # fixed size for a cleaner layout

        self._configure_styles()   # set up ttk styles once
        self._build_layout()       # create and place all widgets

    def _configure_styles(self):
        """Configures ttk widget styles to achieve a modern flat look."""
        style = ttk.Style()
        style.theme_use("clam")  # 'clam' theme allows easy color customization

        # Style for buttons
        style.configure(
            "Accent.TButton",
            font=(FONT_NAME, 11, "bold"),
            foreground="white",
            background=ACCENT_COLOR,
            borderwidth=0,
            focusthickness=0,
            padding=10,
        )
        style.map("Accent.TButton", background=[("active", ACCENT_HOVER)])

        # Style for labels
        style.configure(
            "Header.TLabel",
            font=(FONT_NAME, 18, "bold"),
            foreground=TEXT_COLOR,
            background=BG_COLOR,
        )
        style.configure(
            "Sub.TLabel",
            font=(FONT_NAME, 10),
            foreground=SUBTEXT_COLOR,
            background=BG_COLOR,
        )
        style.configure(
            "Section.TLabel",
            font=(FONT_NAME, 11, "bold"),
            foreground=TEXT_COLOR,
            background=BG_COLOR,
        )

    def _build_layout(self):
        """Creates and arranges every widget in the window."""

        # ---------- HEADER ----------
        ttk.Label(self.root, text="🔐 Text Encryption Tool", style="Header.TLabel").pack(
            pady=(20, 0)
        )
        ttk.Label(
            self.root,
            text="Secure text encryption using Fernet (AES-128 + HMAC)",
            style="Sub.TLabel",
        ).pack(pady=(0, 15))

        # ---------- KEY MANAGEMENT SECTION ----------
        key_frame = tk.Frame(self.root, bg=BG_COLOR)
        key_frame.pack(pady=5)

        ttk.Button(
            key_frame,
            text="🔑 Generate New Key",
            style="Accent.TButton",
            command=self._on_generate_key,
        ).grid(row=0, column=0, padx=5)

        self.key_status_label = ttk.Label(
            key_frame, text="No key generated yet", style="Sub.TLabel"
        )
        self.key_status_label.grid(row=0, column=1, padx=10)

        # ---------- INPUT SECTION ----------
        ttk.Label(self.root, text="Input Text", style="Section.TLabel").pack(
            anchor="w", padx=30, pady=(20, 5)
        )
        self.input_text = tk.Text(
            self.root,
            height=6,
            width=68,
            bg=CARD_COLOR,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,  # cursor color
            font=(FONT_NAME, 11),
            relief="flat",
            wrap="word",
        )
        self.input_text.pack(padx=30, pady=5)

        # ---------- ACTION BUTTONS ----------
        action_frame = tk.Frame(self.root, bg=BG_COLOR)
        action_frame.pack(pady=15)

        ttk.Button(
            action_frame,
            text="🔒 Encrypt",
            style="Accent.TButton",
            command=self._on_encrypt,
        ).grid(row=0, column=0, padx=8)

        ttk.Button(
            action_frame,
            text="🔓 Decrypt",
            style="Accent.TButton",
            command=self._on_decrypt,
        ).grid(row=0, column=1, padx=8)

        ttk.Button(
            action_frame,
            text="🗑 Clear",
            style="Accent.TButton",
            command=self._on_clear,
        ).grid(row=0, column=2, padx=8)

        # ---------- OUTPUT SECTION ----------
        ttk.Label(self.root, text="Output", style="Section.TLabel").pack(
            anchor="w", padx=30, pady=(10, 5)
        )
        self.output_text = tk.Text(
            self.root,
            height=6,
            width=68,
            bg=CARD_COLOR,
            fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR,
            font=(FONT_NAME, 11),
            relief="flat",
            wrap="word",
        )
        self.output_text.pack(padx=30, pady=5)

        # ---------- COPY BUTTON ----------
        ttk.Button(
            self.root,
            text="📋 Copy Output",
            style="Accent.TButton",
            command=self._on_copy_output,
        ).pack(pady=10)

    # ---------------- EVENT HANDLERS ----------------

    def _on_generate_key(self):
        """Called when 'Generate New Key' button is clicked."""
        try:
            crypto_utils.generate_key()
            self.key_status_label.config(text="✅ Key generated (secret.key)")
            messagebox.showinfo(
                "Key Generated",
                "A new encryption key was created and saved as 'secret.key'.\n\n"
                "⚠️ Keep this file safe — anyone with it can decrypt your data!",
            )
        except Exception as e:
            # Catch-all safety net so the GUI never crashes silently
            messagebox.showerror("Error", f"Could not generate key:\n{e}")

    def _on_encrypt(self):
        """Called when 'Encrypt' button is clicked."""
        try:
            plain_text = self.input_text.get("1.0", tk.END).strip()
            encrypted = crypto_utils.encrypt_text(plain_text)
            self._set_output(encrypted)
        except FileNotFoundError as e:
            messagebox.showwarning("No Key Found", str(e))
        except ValueError as e:
            messagebox.showwarning("Input Needed", str(e))
        except Exception as e:
            messagebox.showerror("Encryption Failed", f"Unexpected error:\n{e}")

    def _on_decrypt(self):
        """Called when 'Decrypt' button is clicked."""
        try:
            encrypted_text = self.input_text.get("1.0", tk.END).strip()
            decrypted = crypto_utils.decrypt_text(encrypted_text)
            self._set_output(decrypted)
        except FileNotFoundError as e:
            messagebox.showwarning("No Key Found", str(e))
        except ValueError as e:
            messagebox.showwarning("Input Needed", str(e))
        except Exception as e:
            # Covers InvalidToken and any other decryption errors
            messagebox.showerror("Decryption Failed", str(e))

    def _on_clear(self):
        """Clears both input and output text boxes."""
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)

    def _on_copy_output(self):
        """Copies the output box content to the system clipboard."""
        output = self.output_text.get("1.0", tk.END).strip()
        if not output:
            messagebox.showinfo("Nothing to Copy", "Output box is empty.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(output)
        messagebox.showinfo("Copied", "Output copied to clipboard!")

    def _set_output(self, text: str):
        """Helper to safely overwrite the output text box."""
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, text)


def launch_app():
    """Creates the root Tkinter window and starts the application."""
    root = tk.Tk()
    app = TextEncryptionApp(root)
    root.mainloop()