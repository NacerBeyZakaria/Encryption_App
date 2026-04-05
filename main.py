# main.py
import sys
from PyQt5.QtWidgets import QApplication
from ui.menu_ui import MenuWindow

def main():
    app = QApplication(sys.argv)
    
    # Global stylesheet
    style = """
    QWidget {
        background-color: #1E1E2F;
        color: #F0F0F0;
        font-family: 'Segoe UI', sans-serif;
        font-size: 14px;
    }
    
    QPushButton {
        background-color: #3A3A5C;
        color: #FFFFFF;
        border-radius: 8px;
        padding: 10px;
    }
    QPushButton:hover {
        background-color: #50508B;
    }
    QPushButton:pressed {
        background-color: #282849;
    }

    QLineEdit {
        background-color: #2E2E44;
        border: 2px solid #50508B;
        border-radius: 6px;
        padding: 6px;
        color: #FFFFFF;
    }

    QComboBox {
        background-color: #2E2E44;
        border: 2px solid #50508B;
        border-radius: 6px;
        padding: 5px;
        color: #FFFFFF;
    }

    QLabel {
        font-weight: bold;
        font-size: 15px;
    }
    """
    app.setStyleSheet(style)

    window = MenuWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()