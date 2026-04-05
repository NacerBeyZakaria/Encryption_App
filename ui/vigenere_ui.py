from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QComboBox, QTextEdit
from PyQt5.QtCore import Qt
from ciphers import vignere

class VigenereWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Vigenère Cipher")
        self.resize(700, 600)
        self.setMinimumSize(600, 500)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        title = QLabel("Vigenère Cipher (with steps)")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        self.mode = QComboBox()
        self.mode.addItems(["Encrypt", "Decrypt"])
        layout.addWidget(QLabel("Mode:"))
        layout.addWidget(self.mode)

        self.text = QLineEdit()
        layout.addWidget(QLabel("Text:"))
        layout.addWidget(self.text)

        self.key = QLineEdit()
        layout.addWidget(QLabel("Key:"))
        layout.addWidget(self.key)

        btn = QPushButton("Run")
        btn.clicked.connect(self.run)
        layout.addWidget(btn)

        # RESULT
        self.result = QLabel("")
        self.result.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.result)

        # STEPS AREA 🔥
        self.steps = QTextEdit()
        self.steps.setReadOnly(True)
        layout.addWidget(self.steps)

        self.setLayout(layout)

    def run(self):
        text = self.text.text().upper().replace(" ", "")
        key = self.key.text().upper()

        if not text or not key:
            self.result.setText("⚠ Enter text and key")
            return

        # Repeat key
        full_key = (key * (len(text)//len(key)+1))[:len(text)]

        steps_text = "=== STEPS ===\n"
        steps_text += f"Text : {text}\n"
        steps_text += f"Key  : {full_key}\n\n"

        result = ""

        for i in range(len(text)):
            t = ord(text[i]) - 65
            k = ord(full_key[i]) - 65

            if self.mode.currentText() == "Encrypt":
                val = (t + k) % 26
                op = "+"
            else:
                val = (t - k) % 26
                op = "-"

            letter = chr(val + 65)
            result += letter

            steps_text += f"{text[i]} ({t}) {op} {full_key[i]} ({k}) = {letter}\n"

        self.result.setText(f"Result: {result}")
        self.steps.setText(steps_text)