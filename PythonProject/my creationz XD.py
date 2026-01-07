import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout,
    QPushButton, QLineEdit
)


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CALCULATOR")
        self.setFixedSize(300, 350)

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # Display
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setStyleSheet("font-size: 24px; height: 50px;")
        self.layout.addWidget(self.display)

        # Buttons
        self.buttons = QGridLayout()
        self.layout.addLayout(self.buttons)

        buttons = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('/', 0, 3),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('*', 1, 3),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
            ('0', 3, 0), ('.', 3, 1), ('=', 3, 2), ('+', 3, 3),
            ('C', 4, 0)
        ]

        for text, row, col in buttons:
            btn = QPushButton(text)
            btn.setStyleSheet("font-size: 18px; height: 50px;")
            btn.clicked.connect(lambda checked, t=text: self.on_click(t))
            self.buttons.addWidget(btn, row, col)

    def on_click(self, text):
        if text == 'C':
            self.display.clear()
        elif text == '=':
            try:
                result = eval(self.display.text())
                self.display.setText(str(result))
            except Exception:
                self.display.setText("Błąd")
        else:
            self.display.setText(self.display.text() + text)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    calc = Calculator()
    calc.show()
    sys.exit(app.exec_())
