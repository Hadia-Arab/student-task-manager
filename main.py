from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile


app = QApplication([])

loader = QUiLoader()

ui_file = QFile("main.ui")
ui_file.open(QFile.ReadOnly)

window = loader.load(ui_file)

ui_file.close()


def add_task():
    text = window.taskInput.text()

    if text:
        window.taskList.addItem(text)
        window.taskInput.clear()


def remove_task():
    current = window.taskList.currentRow()

    if current >= 0:
        window.taskList.takeItem(current)


window.addButton.clicked.connect(add_task)
window.removeButton.clicked.connect(remove_task)

window.show()

app.exec()