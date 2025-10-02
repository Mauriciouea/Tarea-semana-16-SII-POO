import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")
        self.root.geometry("400x400")

        # Entrada para nuevas tareas
        self.entry = tk.Entry(root, font=("Arial", 14))
        self.entry.pack(pady=10, padx=10, fill=tk.X)
        self.entry.focus()

        # Botones
        frame_buttons = tk.Frame(root)
        frame_buttons.pack(pady=5)

        self.btn_add = tk.Button(frame_buttons, text="Añadir Tarea", command=self.add_task)
        self.btn_add.grid(row=0, column=0, padx=5)

        self.btn_complete = tk.Button(frame_buttons, text="Marcar Completada", command=self.complete_task)
        self.btn_complete.grid(row=0, column=1, padx=5)

        self.btn_delete = tk.Button(frame_buttons, text="Eliminar Tarea", command=self.delete_task)
        self.btn_delete.grid(row=0, column=2, padx=5)

        # Lista de tareas
        self.listbox = tk.Listbox(root, font=("Arial", 14), selectmode=tk.SINGLE)
        self.listbox.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        # Scrollbar para la lista
        scrollbar = tk.Scrollbar(self.listbox, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.listbox.yview)

        # Bindings para atajos de teclado
        self.entry.bind("<Return>", lambda event: self.add_task())
        self.root.bind("c", lambda event: self.complete_task())
        self.root.bind("C", lambda event: self.complete_task())
        self.root.bind("d", lambda event: self.delete_task())
        self.root.bind("D", lambda event: self.delete_task())
        self.root.bind("<Delete>", lambda event: self.delete_task())
        self.root.bind("<Escape>", lambda event: self.root.quit())

    def add_task(self):
        task = self.entry.get().strip()
        if task:
            self.listbox.insert(tk.END, task)
            self.entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Entrada vacía", "Por favor, ingrese una tarea antes de añadir.")

    def complete_task(self):
        try:
            index = self.listbox.curselection()[0]
            task = self.listbox.get(index)
            # Marcar como completada con prefijo [✓] si no está marcado
            if not task.startswith("[✓] "):
                self.listbox.delete(index)
                self.listbox.insert(index, "[✓] " + task)
                self.listbox.selection_set(index)
        except IndexError:
            messagebox.showinfo("Selección requerida", "Por favor, seleccione una tarea para marcar como completada.")

    def delete_task(self):
        try:
            index = self.listbox.curselection()[0]
            self.listbox.delete(index)
        except IndexError:
            messagebox.showinfo("Selección requerida", "Por favor, seleccione una tarea para eliminar.")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
