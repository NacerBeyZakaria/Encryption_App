from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QComboBox, QMessageBox
from ciphers import cesar, affine, vignere, playfair, substitution, hill

class CipherWindow(QWidget):
    def __init__(self, cipher_name):
        super().__init__()
        self.cipher_name = cipher_name
        self.setWindowTitle(f"{cipher_name} Cipher")
        self.resize(600, 500)   # bigger default size
        self.setMinimumSize(500, 400)  # prevent too small window
        self.init_ui()

    def init_ui(self):
        self.layout = QVBoxLayout()

        # Encryption/Decryption Choice
        self.mode_label = QLabel("Choose mode:")
        self.mode_combo = QComboBox()
        self.mode_combo.addItems(["Encrypt", "Decrypt"])
        self.layout.addWidget(self.mode_label)
        self.layout.addWidget(self.mode_combo)

        # Input text
        self.input_label = QLabel("Enter text:")
        self.input_edit = QLineEdit()
        self.layout.addWidget(self.input_label)
        self.layout.addWidget(self.input_edit)

        # Key input depending on cipher
        self.key_label = QLabel("Enter key(s):")
        self.key_edit = QLineEdit()
        self.layout.addWidget(self.key_label)
        self.layout.addWidget(self.key_edit)

        # Run button
        self.run_btn = QPushButton("Run")
        self.run_btn.clicked.connect(self.run_cipher)
        self.layout.addWidget(self.run_btn)

        # Output
        self.output_label = QLabel("Output:")
        self.layout.addWidget(self.output_label)

        self.setLayout(self.layout)

    def run_cipher(self):
        text = self.input_edit.text().upper()
        mode = self.mode_combo.currentText()
        key = self.key_edit.text().upper()

        try:
            if self.cipher_name == "César":
                k = int(key)
                if mode == "Encrypt":
                    result = cesar.encrypt(text, k)
                else:
                    result = cesar.decrypt(text, k)

            elif self.cipher_name == "Affine":
                a, b = map(int, key.split(","))
                if cesar.utils.gcd(a,26)!=1:
                    raise ValueError("a must be coprime with 26")
                if mode == "Encrypt":
                    result = affine.encrypt(text, a, b)
                else:
                    result = affine.decrypt(text, a, b)

            elif self.cipher_name == "Vigenère":
                if mode == "Encrypt":
                    result = vignere.encrypt(text, key)
                else:
                    result = vignere.decrypt(text, key)

            elif self.cipher_name == "Playfair":
                if mode == "Encrypt":
                    result = playfair.encrypt(text, key)
                else:
                    result = playfair.decrypt(text, key)

            elif self.cipher_name == "Substitution":
                # Frequency analysis only for decryption
                if mode == "Encrypt":
                    QMessageBox.information(self,"Info","Substitution encrypt not implemented, focus on freq analysis decrypt")
                    return
                else:
                    result = substitution.decrypt_freq(text)

            elif self.cipher_name == "Hill":
                # Key input as comma separated numbers, e.g., "3,3,2,5" for 2x2 matrix
                key_matrix = [int(n) for n in key.split(",")]
                if mode == "Encrypt":
                    result = hill.encrypt(text, key_matrix)
                else:
                    result = hill.decrypt(text, key_matrix)

            else:
                result = "Cipher not implemented"

            self.output_label.setText(f"Output: {result}")

        except Exception as e:
            QMessageBox.warning(self,"Error",str(e))