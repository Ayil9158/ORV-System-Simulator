# Ventana que:
# * Efecto HUD (FramelessWindowHint)
# * Botones basicos (No animation, si style)
# * Botones estaticos (No se mueven con el ancho de la ventana)
# * Separa el estilo del codigo de ventana (si .qss)

import sys, os
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton
from PyQt5.QtCore import Qt

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Fondo RGBA con QSS")
        self.resize(400, 300)

        # Activar transparencia real
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(Qt.FramelessWindowHint)  # opcional, estilo "HUD"

        # Botón Cerrar
        self.btn_close = QPushButton('\u2715', self)
        self.btn_close.setFixedSize(30, 30)
        self.btn_close.move(360, 10)
        self.btn_close.clicked.connect(self.on_button_close_click)
        # Boton Restaurar
        self.btn_restore = QPushButton('\u2750', self)
        self.btn_restore.setFixedSize(30, 30)
        self.btn_restore.move(325, 10)
        self.btn_restore.clicked.connect(self.on_button_restore_click)
        # Boton Minimizar
        self.btn_min = QPushButton('\u2013', self)
        self.btn_min.setFixedSize(30, 30)
        self.btn_min.move(290, 10)
        self.btn_min.clicked.connect(self.on_button_min_click)

         # Cargar QSS desde archivo

    def paintEvent(self, event):
        # Pintar el fondo semitransparente
        from PyQt5.QtGui import QPainter, QColor
        painter = QPainter(self)
        color = QColor(48, 198, 236, 180)  # RGBA (coincide con QSS)
        painter.fillRect(self.rect(), color)
        super().paintEvent(event)

    def on_button_close_click(self):
        self.close()
    def on_button_restore_click(self):
        if self.isMaximized():
            self.showNormal()
        else:
            self.showMaximized()
    def on_button_min_click(self):
        self.showMinimized()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    qss_path = os.path.join(os.path.dirname(__file__), 'style.qss')
    try:
        with open(qss_path, 'r') as f:
            app.setStyleSheet(f.read())
    except FileNotFoundError:
        print("⚠️ The file 'style.qss' was not found. Styles not applied.")
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec_())
