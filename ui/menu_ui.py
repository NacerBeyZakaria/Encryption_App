from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from PyQt5.QtCore import Qt

# Import your specific windows
from ui.cesar_ui import CesarWindow
from ui.affine_ui import AffineWindow
from ui.cipher_ui import CipherWindow  # fallback for others
from ui.vigenere_ui import VigenereWindow
from ui.playfair_ui import PlayfairWindow
from ui.transposition_ui import TranspositionWindow

class MenuWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🔐 Encryption App")
        self.resize(600, 500)   # bigger default size
        self.setMinimumSize(500, 400)  # prevent too small window
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(15)

        title = QLabel("Encryption App")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #FFD700;")
        layout.addWidget(title)

        ciphers = ["César", "Affine", "Vigenère", "Playfair", "Substitution", "Hill", "Transposition"]

        for cipher in ciphers:
            btn = QPushButton(cipher)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setMinimumHeight(50)
            btn.clicked.connect(lambda checked, c=cipher: self.open_cipher(c))
            layout.addWidget(btn)

        self.setLayout(layout)

    def open_cipher(self, cipher_name):
        if cipher_name == "César":
            self.cipher_window = CesarWindow()

        elif cipher_name == "Affine":
            self.cipher_window = AffineWindow()

        elif cipher_name == "Vigenère":
            self.cipher_window = VigenereWindow() 

        elif cipher_name == "Playfair":
            self.cipher_window = PlayfairWindow() 
        elif cipher_name == "Transposition":
            self.cipher_window = TranspositionWindow()          

        else:
            # For now, use generic window for others
            self.cipher_window = CipherWindow(cipher_name)

        self.cipher_window.show()