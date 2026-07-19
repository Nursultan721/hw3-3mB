import sys 
from PyQt6.QtWidgets import *

class Window(QWidget):
    def __init__(self):
        super().__init__()


        self.setWindowTitle("Информация о человеке")

        self.name = QLineEdit()
        self.name.setPlaceholderText("Введите имя")
        self.age = QLineEdit()
        self.age.setPlaceholderText("Введите возраст")
        self.gender = QComboBox()
        self.gender.addItems ([
            "Мужской",
            "Женский", 
            "Не скажу"
        ])
        self.btn = QPushButton("Показать")
        self.label = QLabel()

        layout =  QVBoxLayout()

        layout.addWidget(self.name)
        layout.addWidget(self.age)
        layout.addWidget(self.gender)
        layout.addWidget(self.btn)
        layout.addWidget(self.label)

        self.setLayout(layout)

        self.btn.clicked.connect(self.add_btn)

    def add_btn(self):
        name = self.name.text()
        age = self.age.text()
        gender = self.gender.currentText()

        if name and age:
            self.label.setText(f"Имя: {name} \nВозраст: {age} \nПол: {gender}")
        else:
            self.label.setText("Заполните все поля!")



app = QApplication(sys.argv)
window = Window()
window.resize(500, 300)
window.show()
app.exec()


