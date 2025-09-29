import sys
import json
import os
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QListWidget, QMessageBox
)

DATA_FILE = "tasks.json"

class ToDoApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Простой To-Do список")
        self.setGeometry(200, 200, 400, 400)

        main_layout = QVBoxLayout()
        input_layout = QHBoxLayout()

        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Введите задачу...")
        self.task_input.setToolTip("Введите текст новой задачи")

        add_button = QPushButton("Добавить")
        add_button.setToolTip("Добавить задачу в список")
        add_button.clicked.connect(self.add_task)

        input_layout.addWidget(self.task_input)
        input_layout.addWidget(add_button)

        self.task_list = QListWidget()
        self.task_list.setToolTip("Список задач. Двойной клик переносит задачу в поле ввода")
        self.task_list.itemDoubleClicked.connect(self.load_task_into_input)

        btn_layout = QHBoxLayout()
        edit_button = QPushButton("Редактировать")
        edit_button.setToolTip("Редактировать выбранную задачу")
        edit_button.clicked.connect(self.edit_task)

        delete_button = QPushButton("Удалить")
        delete_button.setToolTip("Удалить выбранную задачу")
        delete_button.clicked.connect(self.delete_task)

        clear_button = QPushButton("Очистить всё")
        clear_button.setToolTip("Очистить весь список задач")
        clear_button.clicked.connect(self.clear_tasks)

        btn_layout.addWidget(edit_button)
        btn_layout.addWidget(delete_button)
        btn_layout.addWidget(clear_button)

        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(btn_layout)
        self.setLayout(main_layout)

        self.load_tasks()

    def save_tasks(self):
        tasks = [self.task_list.item(i).text() for i in range(self.task_list.count())]
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, ensure_ascii=False, indent=2)

    def load_tasks(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                try:
                    tasks = json.load(f)
                    self.task_list.addItems(tasks)
                except json.JSONDecodeError:
                    pass

    def add_task(self):
        text = self.task_input.text().strip()
        if not text:
            QMessageBox.warning(self, "Ошибка", "Нельзя добавить пустую задачу!")
            return
        self.task_list.addItem(text)
        self.task_input.clear()
        self.save_tasks()

    def edit_task(self):
        current_item = self.task_list.currentItem()
        if not current_item:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для редактирования!")
            return
        text = self.task_input.text().strip()
        if not text:
            QMessageBox.warning(self, "Ошибка", "Поле ввода пустое!")
            return
        current_item.setText(text)
        self.task_input.clear()
        self.save_tasks()

    def delete_task(self):
        current_item = self.task_list.currentItem()
        if not current_item:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для удаления!")
            return

        reply = QMessageBox.question(
            self, "Подтверждение",
            "Удалить выбранную задачу?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            row = self.task_list.row(current_item)
            self.task_list.takeItem(row)
            self.save_tasks()

    def clear_tasks(self):
        if self.task_list.count() == 0:
            QMessageBox.information(self, "Инфо", "Список уже пуст.")
            return

        reply = QMessageBox.question(
            self, "Подтверждение",
            "Очистить весь список?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.task_list.clear()
            self.save_tasks()

    def load_task_into_input(self, item):
        self.task_input.setText(item.text())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ToDoApp()
    window.show()
    sys.exit(app.exec())