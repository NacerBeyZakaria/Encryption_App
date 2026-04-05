from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QTextEdit, QGridLayout
)
from PyQt5.QtCore import Qt, QTimer
from ciphers import transposition


class TranspositionWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Transposition Cipher")
        self.resize(900, 650)
        self.setMinimumSize(800, 600)
        self.init_ui()

    # ================= UI =================
    def init_ui(self):
        self.layout = QVBoxLayout()

        title = QLabel("Columnar Transposition (Rows ↔ Columns)")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size:20px; font-weight:bold;")
        self.layout.addWidget(title)

        self.layout.addWidget(QLabel("Mode:"))
        self.mode = QComboBox()
        self.mode.addItems(["Encrypt", "Decrypt"])
        self.layout.addWidget(self.mode)

        self.layout.addWidget(QLabel("Text:"))
        self.text = QLineEdit()
        self.layout.addWidget(self.text)

        self.layout.addWidget(QLabel("Key:"))
        self.key = QLineEdit()
        self.layout.addWidget(self.key)

        btn = QPushButton("Run")
        btn.clicked.connect(self.run)
        self.layout.addWidget(btn)

        self.grid = QGridLayout()
        self.layout.addLayout(self.grid)

        self.steps = QTextEdit()
        self.steps.setReadOnly(True)
        self.layout.addWidget(self.steps)

        self.setLayout(self.layout)

    # ================= TABLE DISPLAY =================
    def show_table(self, table, key_order):
        self.labels = []

        while self.grid.count():
            item = self.grid.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        rows = len(table)
        cols = len(table[0])

        # Header
        for c in range(cols):
            lbl = QLabel(str(key_order[c]))
            lbl.setAlignment(Qt.AlignCenter)
            lbl.setStyleSheet("color: yellow; font-weight:bold;")
            self.grid.addWidget(lbl, 0, c)

        # Table
        for r in range(rows):
            row_labels = []
            for c in range(cols):
                lbl = QLabel(table[r][c])
                lbl.setAlignment(Qt.AlignCenter)
                lbl.setStyleSheet("""
                    border:1px solid white;
                    padding:10px;
                    font-size:16px;
                    background:#1E1E2F;
                    color:white;
                """)
                self.grid.addWidget(lbl, r+1, c)
                row_labels.append(lbl)
            self.labels.append(row_labels)

    def highlight(self, r, c, color):
        self.labels[r][c].setStyleSheet(f"""
            border:2px solid white;
            padding:10px;
            font-size:16px;
            background:{color};
            color:black;
        """)

    def reset_colors(self):
        for row in self.labels:
            for lbl in row:
                lbl.setStyleSheet("""
                    border:1px solid white;
                    padding:10px;
                    font-size:16px;
                    background:#1E1E2F;
                    color:white;
                """)

    # ================= MAIN =================
    def run(self):
        text = transposition.clean_text(self.text.text())
        key = self.key.text()

        if not text or not key:
            self.steps.setText("⚠ Enter text and key")
            return

        self.key_order = transposition.get_key_order(key)
        self.read_order = sorted(range(len(self.key_order)), key=lambda x: self.key_order[x])

        if self.mode.currentText() == "Encrypt":
            self.table = transposition.build_table(text, key)
            self.animation_mode = "encrypt"
        else:
            cols = len(key)
            rows = (len(text) + cols - 1) // cols
            self.table = [["" for _ in range(cols)] for _ in range(rows)]
            self.animation_mode = "decrypt"

        self.show_table(self.table, self.key_order)

        self.steps.clear()
        self.current_col = 0
        self.result = ""
        self.clean_input = text

        self.steps.append(f"Key order: {self.key_order}")
        self.steps.append(f"Column order: {self.read_order}\n")

        self.timer = QTimer()
        self.timer.timeout.connect(self.process_column)
        self.timer.start(1000)

    # ================= ANIMATION =================
    def process_column(self):
        if self.current_col >= len(self.read_order):
            self.timer.stop()

            if self.animation_mode == "decrypt":
                final = ""
                for r in range(len(self.table)):
                    for c in range(len(self.table[0])):
                        final += self.table[r][c]
                self.result = final

            self.steps.append(f"\n✅ Final Result: {self.result}")
            return

        self.reset_colors()
        col = self.read_order[self.current_col]

        if self.animation_mode == "encrypt":
            self.steps.append(f"Reading column {col}")

            for r in range(len(self.table)):
                self.highlight(r, col, "#4CAF50")
                self.result += self.table[r][col]

        else:
            self.steps.append(f"Filling column {col}")

            for r in range(len(self.table)):
                if len(self.result) < len(self.clean_input):
                    char = self.clean_input[len(self.result)]
                    self.table[r][col] = char
                    self.labels[r][col].setText(char)
                    self.highlight(r, col, "#FF6B6B")
                    self.result += char

        self.current_col += 1