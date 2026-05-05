import tkinter as tk
from tkinter import messagebox
import random
import json
import os

HISTORY_FILE = "task_history.json"

# Функция для загрузки истории с обработкой ошибок
def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                return []
            return data
    except (json.JSONDecodeError, FileNotFoundError):
        return []

# Класс для управления задачами и историей
class TaskManager:
    def __init__(self):
        self.tasks = [
            {"task": "Прочитать статью", "type": "учёба"},
            {"task": "Сделать зарядку", "type": "спорт"},
            {"task": "Сделать домашку", "type": "учёба"},
            {"task": "Убрать комнату", "type": "работа"},
            {"task": "Прогулка на свежем воздухе", "type": "спорт"},
        ]
        self.history = load_history()

    def save_history(self):
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=4)

    def filter_tasks(self, task_type):
        if task_type == "Все":
            return self.tasks
        return [t for t in self.tasks if t["type"] == task_type]

    def generate_task(self, task_type):
        filtered = self.filter_tasks(task_type)
        if not filtered:
            return None
        task = random.choice(filtered)
        self.history.append(task)
        self.save_history()
        return task

    def add_task(self, task_text, task_type):
        task_text = task_text.strip()
        task_type = task_type.strip().lower()
        if not task_text:
            raise ValueError("Задача не может быть пустой!")
        if task_type not in ["учёба", "спорт", "работа"]:
            raise ValueError("Тип задачи должен быть: учёба, спорт или работа")
        self.tasks.append({"task": task_text, "type": task_type})

# Создаём объект менеджера задач
tm = TaskManager()

# ----------- GUI -----------

root = tk.Tk()
root.title("Random Task Generator")
root.geometry("500x500")

# Метка для текущей задачи
current_task_label = tk.Label(root, text="Нажмите 'Сгенерировать задачу'", font=("Arial", 14))
current_task_label.pack(pady=10)

# Фильтр по типу
filter_var = tk.StringVar(value="Все")
filter_menu = tk.OptionMenu(root, filter_var, "Все", "учёба", "спорт", "работа")
filter_menu.pack(pady=5)

# История задач
history_label = tk.Label(root, text="История задач:")
history_label.pack()
history_list = tk.Listbox(root, width=50)
history_list.pack(pady=5)

# Функция обновления списка истории
def update_history_list():
    history_list.delete(0, tk.END)
    for t in tm.history:
        history_list.insert(tk.END, f"{t['task']} ({t['type']})")

update_history_list()

# Генерация случайной задачи
def generate_task_gui():
    task_type = filter_var.get()
    task = tm.generate_task(task_type)
    if task is None:
        messagebox.showwarning("Внимание", "Нет задач для выбранного типа!")
        return
    current_task_label.config(text=f"Случайная задача: {task['task']} ({task['type']})")
    update_history_list()

generate_btn = tk.Button(root, text="Сгенерировать задачу", command=generate_task_gui)
generate_btn.pack(pady=5)

# Добавление новой задачи через GUI
tk.Label(root, text="Новая задача:").pack()
task_entry = tk.Entry(root, width=30)
task_entry.pack()
tk.Label(root, text="Тип (учёба, спорт, работа):").pack()
type_entry = tk.Entry(root, width=30)
type_entry.pack()

def add_task_gui():
    task_text = task_entry.get()
    task_type = type_entry.get()
    try:
        tm.add_task(task_text, task_type)
        messagebox.showinfo("Успех", f"Задача '{task_text}' добавлена!")
        task_entry.delete(0, tk.END)
        type_entry.delete(0, tk.END)
    except ValueError as e:
        messagebox.showerror("Ошибка", str(e))

add_btn = tk.Button(root, text="Добавить задачу", command=add_task_gui)
add_btn.pack(pady=5)

root.mainloop()