#todolist Task

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Task-1 To-Do List")
root.geometry("400x450")
root.resizable(False, False)
root.configure(bg = "lightgreen")

tasks = []

def add_task():
    task = entry.get()
    if task == "":
        messagebox.showwarning("Warning", "Please enter a task")
    else:
        tasks.append(task)
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
        
        
def delete_task():
    try:
        index = listbox.curselection()[0]
        listbox.delete(index)
        tasks.pop(index)
    except :
        messagebox.showwarning("Warning", "Please select a task to delete")
        
        
def clear_tasks():
    listbox.delete(0, tk.END)
    tasks.clear()
    
    
title = tk.Label(root, text = "TO-DO LIST", font=("Arial", 18, "bold"))
title.pack(pady = 10)

entry = tk.Entry(root,font =("Arial", 12), width = 28)
entry.pack(pady = 10)

add_btn = tk.Button(root, text = "Add Task" , width = 20, command = add_task)
add_btn.pack(pady= 5)

delete_btn = tk.Button(root, text = "Delete Task", width = 20, command = delete_task)
delete_btn.pack(pady = 5)

clear_btn = tk.Button(root, text = "Clear All",  width = 20, command=clear_tasks)
clear_btn.pack(pady= 5)

listbox = tk.Listbox(root, font=("Arial", 12) , width = 35, height = 10)
listbox.pack(pady = 10)

root.mainloop()