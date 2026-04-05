from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QTextEdit, QGridLayout
)
from PyQt5.QtCore import Qt, QTimer


class PlayfairWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Playfair Cipher")
        self.resize(800, 650)
        self.setMinimumSize(1000, 900)
        self.init_ui()

    # ================= UI =================
    def init_ui(self):
        self.layout = QVBoxLayout()

        title = QLabel("Playfair Cipher (Matrix + Animation)")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size:20px; font-weight:bold;")
        self.layout.addWidget(title)

        # Mode
        self.layout.addWidget(QLabel("Mode:"))
        self.mode = QComboBox()
        self.mode.addItems(["Encrypt", "Decrypt"])
        self.layout.addWidget(self.mode)

        # Text
        self.layout.addWidget(QLabel("Text:"))
        self.text = QLineEdit()
        self.layout.addWidget(self.text)

        # Key
        self.layout.addWidget(QLabel("Key:"))
        self.key = QLineEdit()
        self.layout.addWidget(self.key)

        # Run button
        btn = QPushButton("Run")
        btn.clicked.connect(self.run)
        self.layout.addWidget(btn)

        # MATRIX
        self.matrix_layout = QGridLayout()
        self.layout.addLayout(self.matrix_layout)

        # STEPS
        self.steps = QTextEdit()
        self.steps.setReadOnly(True)
        self.layout.addWidget(self.steps)

        self.setLayout(self.layout)

    # ================= MATRIX =================
    def generate_matrix(self, key):
        key = key.upper().replace("W", "V")

        seen = set()
        matrix_list = []

        # Add key letters
        for c in key:
            if c.isalpha() and c not in seen:
                seen.add(c)
                matrix_list.append(c)

        # Add alphabet without W
        for i in range(65, 91):
            c = chr(i)
            if c == "W":
                continue
            if c not in seen:
                seen.add(c)
                matrix_list.append(c)

        return [matrix_list[i*5:(i+1)*5] for i in range(5)]

    def show_matrix(self, matrix):
        self.labels = [[None]*5 for _ in range(5)]

        # Clear old
        while self.matrix_layout.count():
            item = self.matrix_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        for i in range(5):
            for j in range(5):
                label = QLabel(matrix[i][j])
                label.setAlignment(Qt.AlignCenter)
                label.setStyleSheet("""
                    border:2px solid #00CED1;
                    padding:15px;
                    font-size:18px;
                    background-color:#1E1E2F;
                    color:white;
                """)
                self.matrix_layout.addWidget(label, i, j)
                self.labels[i][j] = label

    # ================= HELPERS =================
    def reset_colors(self):
        for i in range(5):
            for j in range(5):
                self.labels[i][j].setStyleSheet("""
                    border:2px solid #00CED1;
                    padding:15px;
                    font-size:18px;
                    background-color:#1E1E2F;
                    color:white;
                """)

    def highlight(self, r, c, color):
        self.labels[r][c].setStyleSheet(f"""
            border:2px solid white;
            padding:15px;
            font-size:18px;
            background-color:{color};
            color:black;
        """)

    def find_pos(self, matrix, char):
        for i in range(5):
            for j in range(5):
                if matrix[i][j] == char:
                    return i, j

    def create_pairs(self, text):
        text = text.upper().replace("W", "V").replace(" ", "")
        pairs = []
        i = 0

        while i < len(text):
            a = text[i]
            if i+1 < len(text):
                b = text[i+1]
                if a == b:
                    pairs.append((a, "X"))
                    i += 1
                else:
                    pairs.append((a, b))
                    i += 2
            else:
                pairs.append((a, "X"))
                i += 1

        return pairs

    # ================= MAIN =================
    def run(self):
        key = self.key.text()
        text = self.text.text()

        if not key or not text:
            self.steps.setText("⚠ Enter key and text")
            return

        # Generate matrix
        self.matrix = self.generate_matrix(key)
        self.show_matrix(self.matrix)

        # Prepare pairs
        self.pairs = self.create_pairs(text)
        self.current_index = 0
        self.final_result = ""

        self.steps.clear()
        self.steps.append(f"Pairs: {self.pairs}\n")

        # Start animation
        self.timer = QTimer()
        self.timer.timeout.connect(self.process_pair)
        self.timer.start(1200)

    # ================= ANIMATION =================
    def process_pair(self):
        if self.current_index >= len(self.pairs):
            self.timer.stop()
            self.steps.append(f"\n✅ Final Result: {self.final_result}")
            return

        self.reset_colors()

        a, b = self.pairs[self.current_index]

        r1, c1 = self.find_pos(self.matrix, a)
        r2, c2 = self.find_pos(self.matrix, b)

        # Highlight input 🔴
        self.highlight(r1, c1, "#FF6B6B")
        self.highlight(r2, c2, "#FF6B6B")

        explanation = f"Pair {a}{b}: "

        # RULES
        if r1 == r2:
            explanation += "Same row → shift right"
            c1_new = (c1 + 1) % 5
            c2_new = (c2 + 1) % 5
            r1_new, r2_new = r1, r2

        elif c1 == c2:
            explanation += "Same column → shift down"
            r1_new = (r1 + 1) % 5
            r2_new = (r2 + 1) % 5
            c1_new, c2_new = c1, c2

        else:
            explanation += "Rectangle → swap columns"
            r1_new, c1_new = r1, c2
            r2_new, c2_new = r2, c1

        # Highlight result 🟢
        self.highlight(r1_new, c1_new, "#4CAF50")
        self.highlight(r2_new, c2_new, "#4CAF50")

        new_a = self.matrix[r1_new][c1_new]
        new_b = self.matrix[r2_new][c2_new]

        explanation += f" → {new_a}{new_b}"

        self.steps.append(explanation)

        self.final_result += new_a + new_b

        self.current_index += 1