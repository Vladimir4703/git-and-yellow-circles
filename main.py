import sys
import random

from PyQt6 import uic
from PyQt6.QtCore import QPoint
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout


class Circles(QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi('Ui.ui', self)

        layout = self.findChild(QVBoxLayout, 'verticalLayout')
        layout.addStretch()

        self.circles_list_coordinates = []

        self.generate_circles.clicked.connect(self.generate_circles_method)

    def generate_circles_method(self):
        circles_num = random.randrange(1, 11)
        self.circles_list_coordinates = [(random.randrange(50, 550), random.randrange(0, 600),
                                    random.randrange(1, 100)) for _ in range(circles_num)]

        self.update()

    def paintEvent(self, a0):
        painter = QPainter(self)
        painter.setBrush(QColor(255, 255, 0))

        for circle in self.circles_list_coordinates:
            painter.drawEllipse(QPoint(circle[0], circle[1]), circle[2], circle[-1])



if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Circles()
    window.show()
    sys.exit(app.exec())