from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QComboBox
from PyQt5.QtCore import Qt
from ciphers import cesar

class CesarWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("César Cipher")
        self.resize(600, 500)   # bigger default size
        self.setMinimumSize(500, 400)  # prevent too small window
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)

        title = QLabel("César Cipher")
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

        # Key k
        layout.addWidget(QLabel("Shift (k):"))
        self.k = QLineEdit()
        self.k.setPlaceholderText("Enter integer value")
        layout.addWidget(self.k)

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
            k = int(self.k.text())
        except:
            self.output.setText("⚠ k must be an integer")
            return

        if self.mode.currentText() == "Encrypt":
            result = cesar.encrypt(text, k)
        else:
            result = cesar.decrypt(text, k)

        self.output.setText(result)