from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QComboBox
from PyQt5.QtCore import Qt
from ciphers import affine
from utils import gcd

class AffineWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Affine Cipher")
        self.resize(600, 500)   # bigger default size
        self.setMinimumSize(500, 400)  # prevent too small window
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)

        title = QLabel("Affine Cipher")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(title)

        # Mode
        layout.addWidget(QLabel("Mode:"))
        self.mode = QComboBox()
        self.mode.addItems(["Encrypt", "Decrypt"])
        layout.addWidget(self.mode)

        # Text
        layout.addWidget(QLabel("Text:"))
        self.text = QLineEdit()
        self.text.setPlaceholderText("Enter text")
        layout.addWidget(self.text)

        # a
        layout.addWidget(QLabel("Parameter a (must be coprime with 26):"))
        self.a_input = QLineEdit()
        self.a_input.setPlaceholderText("Example: 5, 7, 11...")
        layout.addWidget(self.a_input)

        # b
        layout.addWidget(QLabel("Parameter b (0 ≤ b ≤ 25):"))
        self.b_input = QLineEdit()
        self.b_input.setPlaceholderText("Enter value between 0 and 25")
        layout.addWidget(self.b_input)

        # Button
        btn = QPushButton("Run")
        btn.clicked.connect(self.run)
        layout.addWidget(btn)

        # Output
        layout.addWidget(QLabel("Result:"))
        self.output = QLabel("")
        self.output.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.output)

        self.setLayout(layout)

    def run(self):
        text = self.text.text().upper()

        try:
            a = int(self.a_input.text())
            b = int(self.b_input.text())
        except:
            self.output.setText("⚠ a and b must be integers")
            return

        # Validation
        if gcd(a, 26) != 1:
            self.output.setText("⚠ a must be coprime with 26")
            return

        if not (0 <= b <= 25):
            self.output.setText("⚠ b must be between 0 and 25")
            return

        if self.mode.currentText() == "Encrypt":
            result = affine.encrypt(text, a, b)
        else:
            result = affine.decrypt(text, a, b)

        self.output.setText(result)