import sys, os
from PyQt5.QtWidgets import (QApplication, QWidget, QComboBox, QPushButton,
                             QLabel, QVBoxLayout, QHBoxLayout)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QCursor

from Animations import close_with_animation, open_with_animation
from CharacterInformation import lee_hyunsung, kim_namwoon
from CharacterWindow import CharacterWindow
from FancyContainers import FancyContainer1, FancyContainer2

class CharacterSelector(FancyContainer1):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Select Character')
        self.setFixedSize(300, 200)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(Qt.FramelessWindowHint)

        str_section = "CHARACTER SELECTOR"

        # Add the characters
        self.characters = {
            "Lee Hyunsung": lee_hyunsung,
            "Kim Namwoon": kim_namwoon
        }

        self.open_windows = []

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 15)



        ################ TOP SECTION ######################
        # Create section
        top_container = FancyContainer2()
        top_container.setObjectName("TopContainer")
        top_layout = QHBoxLayout(top_container)
        main_layout.addWidget(top_container)

        # Title
        self.label_title = QLabel("< " + str_section + " >", self)
        self.label_title.setObjectName("ShortTitle")
        top_layout.addWidget(self.label_title)
        top_layout.addStretch()

        # Buttons
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(0) # Quit space between btns

        self.btn_min = QPushButton('\u2013')
        self.btn_close = QPushButton('\u2715')

        for btn in [self.btn_min, self.btn_close]:
            btn.setFixedSize(25, 25) # Size of buttons
            btn.setCursor(QCursor(Qt.PointingHandCursor)) # Set cursor
            btn_layout.addWidget(btn) # Add to layout

            # Connect the buttons
        self.btn_min.clicked.connect(self.showMinimized)
        self.btn_close.clicked.connect(lambda: close_with_animation(self))

        top_layout.addLayout(btn_layout)



        ################ BODY SECTION #####################
        # Create section
        body_container = QWidget()
        body_container.setObjectName("BodyContainer")
        body_layout = QVBoxLayout(body_container)
        main_layout.addWidget(body_container)
        main_layout.addStretch()

        # Buttons
        self.combo = QComboBox()
        self.combo.addItems(self.characters.keys())
        body_layout.addWidget(self.combo)

        self.btn_open = QPushButton('🕮')
        self.btn_open.setFixedSize(100, 45)
        self.btn_open.clicked.connect(self.open_character)
        body_layout.addWidget(self.btn_open, alignment=Qt.AlignCenter)

        body_container.setLayout(body_layout)


    def open_character(self):
        name = self.combo.currentText()
        info = self.characters[name]
        # Close CharacterSelector
        def _after_close():
            try:
                window = CharacterWindow(info)
                window.show()
                window.raise_()
                window.activateWindow()
                self.open_windows.append(window)
            except Exception as e:
                import traceback
                print("Ocurrió un error al abrir CharacterWindow:")
                traceback.print_exc()
        close_with_animation(self, on_finished=_after_close)

    def showEvent(self, event):
        super().showEvent(event)
        open_with_animation(self)
    def closeEvent(self, event):
        if getattr(self, '_animating_close', False):
            event.accept()
        event.ignore() # Prevent it from closing immediately.
        close_with_animation(self)# Execute the animation

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton and self.label_title.underMouse():
            self._startPos = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton and self._startPos:
            self.move(event.globalPos() - self._startPos)
            event.accept()
    def mouseReleaseEvent(self, event):
        self._startPos = None

if __name__ == '__main__':
    app = QApplication(sys.argv)

    qss_path = os.path.join(os.path.dirname(__file__), 'style.qss')
    try:
        with open(qss_path, 'r') as f:
            app.setStyleSheet(f.read())
    except FileNotFoundError:
        print("⚠️ The file 'style.qss' was not found. Styles not applied.")
    selector = CharacterSelector()
    selector.show()
    sys.exit(app.exec())
