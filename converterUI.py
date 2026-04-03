#Zach Julian | GUI Development | Assignment 7
import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton, QLabel, QLineEdit, QGroupBox, QRadioButton, QGridLayout,QVBoxLayout, QMessageBox
from PySide6.QtGui import QPixmap

INCH_TO_METER = 0.0254


class MainWindow(QMainWindow):
    def init(self):
        #init the window and set the size and title
        super().init()
        self.setWindowTitle("Unit Converter")
        self.setGeometry(100, 100, 500, 500)
        self._buildUI_(self)
        self._buttonEvents_(self)
        self._reset_(self)
        
    def _buildUI_(self):
        #Central widget is what all other widgets fall under
        central = QWidget(self)
        self.setCentralWidget(central)
        #define the main controls. Input, and buttons
        self.inputValue = QLineEdit()
        self.inputValue.setPlaceholderText("e.g., 5 or 7.8")
        self.radioGroup = QGroupBox(True)
        self.radioBtnA = QRadioButton("Inches to Meters")
        self.radioBtnB = QRadioButton("Meters to Inches")
        self.radioBtnA.setEnabled(True)
        radioBox = QVBoxLayout()
        radioBox.addWidget(self.radioBtnA)
        radioBox.addWidget(self.radioBtnB)
        self.radioGroup.setLayout(radioBox)
        self.btnConvert = QPushButton("Convert")
        self.btnClear = QPushButton("Clear")
        self.btnExit = QPushButton("Exit")
        

        
        #Define the remaining labels
        self.lblResults = QLabel()
        self.lblResults.setStyleSheet("font-size: 18pt; background-color: green")
        
        pixmap = QPixmap("house.png")
        self.image = QLabel()
        self.image.setPixmap(pixmap)
        
        #create the grid layout, add widgets
        layout = QGridLayout(central)
        layout.addWidget(self.image, 1, 1, alignment=Qt.AlignLeft)
        layout.addWidget(self.inputValue, 1, 2, alignment=Qt.AlignHCenter)
        layout.addWidget(self.radioGroup, 2, 2, alignment=Qt.AlignHCenter)        
        layout.addWidget(self.lblResults, 3, 1, alignment=Qt.AlignCenter)
        layout.addWidget(self.btnConvert, 4, 1, alignment=Qt.AlignLeft)
        layout.addWidget(self.btnClear, 4, 2, alignment=Qt.AlignRight)
        layout.addWidget(self.btnExit, 4, 3, alignment=Qt.AlignHCenter)
 
 #reset all the changing widgets   
    def _reset_(self):
        self.inputValue.clear()
        self.lblResults.clear()
        self.radioBtnA.setEnabled(True)
        self.inputValue.setFocus()
        
#Connect buttons to methods
    def _buttonEvents_(self):
        self.btnConvert.clicked.connect(self.on_convert)
        self.btnClear.clicked.connect(self._reset_)
        self.btnExit.clicked.connect(QApplication.instance().quit)

#Logic for convert function
    def on_convert(self):
        text = self.inputValue.text.strip()
        try:
            value = float(text)
        except ValueError:
            self.error("Please enter a numerical value")
            return
        if value <= 0:
            self.error("Value must be positive")
            return
        
        if self.radioBtnA.isChecked():
            solution = value *INCH_TO_METER
            self.lblResult.setText(f"{value:.3f} inches = {solution:.3f} meters")
        else:
            solution = value / INCH_TO_METER
            self.lblResult.setText(f"{value:.3f} meters = {solution:.3f} inches")
            
    def error(self, message: str):
        QMessageBox.critical(self, "Error", message)
    
app = QApplication()
w = MainWindow()
w.resize(720, 320)
w.show()
app.exec()
