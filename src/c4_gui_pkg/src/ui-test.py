from PyQt5 import QtWidgets
import sys

class MinimalGUI(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        button = QtWidgets.QPushButton("Click Me", self)
        button.clicked.connect(self.button_clicked)
        layout = QtWidgets.QVBoxLayout(self)
        layout.addWidget(button)

    def button_clicked(self):
        print("Button Clicked in Minimal GUI")

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    gui = MinimalGUI()
    gui.show()
    sys.exit(app.exec_())