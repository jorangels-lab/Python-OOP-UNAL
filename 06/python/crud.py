import csv
import os
import tkinter as tk
from tkinter import messagebox, ttk


class User:
    def __init__(self, identifier, name, email):
        self.identifier = identifier
        self.name = name
        self.email = email


class CrudApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Actividad 6 - CRUD de usuarios")
        self.root.geometry("1000x560")
        self.root.resizable(False, False)

        self.dataPath = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "users.txt"
        )
        self.users = []
        self.selectedIdentifier = None

        container = tk.Frame(root, padx=22, pady=18)
        container.pack(fill="both", expand=True)
        container.grid_columnconfigure(1, weight=1)
        container.grid_rowconfigure(0, weight=1)

        formFrame = tk.LabelFrame(
            container, text="Datos del usuario", padx=16, pady=14
        )
        formFrame.grid(row=0, column=0, sticky="nsew", padx=(0, 14))

        tk.Label(formFrame, text="Identificación:").grid(row=0, column=0, sticky="w", pady=4)
        self.identifierEntry = tk.Entry(formFrame, width=26)
        self.identifierEntry.grid(row=0, column=1, sticky="ew", padx=(8, 0), pady=4)

        tk.Label(formFrame, text="Nombre:").grid(row=1, column=0, sticky="w", pady=4)
        self.nameEntry = tk.Entry(formFrame, width=26)
        self.nameEntry.grid(row=1, column=1, sticky="ew", padx=(8, 0), pady=4)

        tk.Label(formFrame, text="Correo:").grid(row=2, column=0, sticky="w", pady=4)
        self.emailEntry = tk.Entry(formFrame, width=26)
        self.emailEntry.grid(row=2, column=1, sticky="ew", padx=(8, 0), pady=4)

        buttons = tk.Frame(formFrame)
        buttons.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(16, 0))
        buttons.grid_columnconfigure(0, weight=1)
        buttons.grid_columnconfigure(1, weight=1)

        tk.Button(buttons, text="Create", command=self.create).grid(
            row=0, column=0, sticky="ew", padx=(0, 4), pady=3
        )
        tk.Button(buttons, text="Read", command=self.read).grid(
            row=0, column=1, sticky="ew", padx=(4, 0), pady=3
        )
        tk.Button(buttons, text="Update", command=self.update).grid(
            row=1, column=0, sticky="ew", padx=(0, 4), pady=3
        )
        tk.Button(buttons, text="Delete", command=self.delete).grid(
            row=1, column=1, sticky="ew", padx=(4, 0), pady=3
        )

        self.status = tk.Label(
            formFrame, text="", anchor="w", justify="left", wraplength=260
        )
        self.status.grid(row=4, column=0, columnspan=2, sticky="w", pady=(14, 0))

        tableFrame = tk.LabelFrame(
            container, text="Usuarios registrados", padx=12, pady=12
        )
        tableFrame.grid(row=0, column=1, sticky="nsew")

        columns = ("identifier", "name", "email")
        self.table = ttk.Treeview(
            tableFrame, columns=columns, show="headings", height=16
        )
        self.table.heading("identifier", text="Identificación")
        self.table.heading("name", text="Nombre")
        self.table.heading("email", text="Correo")
        self.table.column("identifier", width=130)
        self.table.column("name", width=210)
        self.table.column("email", width=300)

        scrollbar = ttk.Scrollbar(
            tableFrame, orient="vertical", command=self.table.yview
        )
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.table.bind("<<TreeviewSelect>>", self.selectRow)

        self.read()

    def loadUsers(self):
        users = []
        if not os.path.exists(self.dataPath):
            return users
        try:
            with open(self.dataPath, newline="", encoding="utf-8") as file:
                for row in csv.reader(file):
                    if len(row) == 3:
                        users.append(User(row[0], row[1], row[2]))
        except OSError:
            return users
        return users

    def saveUsers(self):
        with open(self.dataPath, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            for user in self.users:
                writer.writerow([user.identifier, user.name, user.email])

    def refreshTable(self):
        for item in self.table.get_children():
            self.table.delete(item)
        for user in self.users:
            self.table.insert(
                "",
                tk.END,
                iid=user.identifier,
                values=(user.identifier, user.name, user.email),
            )

    def readValues(self):
        return (
            self.identifierEntry.get().strip(),
            self.nameEntry.get().strip(),
            self.emailEntry.get().strip(),
        )

    def validate(self, identifier, name, email, originalIdentifier=None):
        if not identifier or not name or not email:
            raise ValueError("Todos los campos son obligatorios.")
        if not identifier.isdigit():
            raise ValueError("La identificación debe contener solo números.")
        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("El correo no tiene un formato válido.")
        for user in self.users:
            if user.identifier == identifier and user.identifier != originalIdentifier:
                raise ValueError("Ya existe un usuario con esa identificación.")

    def clearForm(self):
        self.identifierEntry.delete(0, tk.END)
        self.nameEntry.delete(0, tk.END)
        self.emailEntry.delete(0, tk.END)
        self.table.selection_remove(self.table.selection())
        self.selectedIdentifier = None
        self.identifierEntry.focus_set()

    def create(self):
        identifier, name, email = self.readValues()
        try:
            self.validate(identifier, name, email)
        except ValueError as error:
            self.showMessage(str(error), True)
            return
        self.users.append(User(identifier, name, email))
        try:
            self.saveUsers()
        except OSError:
            self.users.pop()
            self.showMessage("No se pudo escribir el archivo users.txt.", True)
            return
        self.refreshTable()
        self.clearForm()
        self.showMessage(f"Usuario {name} creado correctamente.", False)

    def read(self):
        self.users = self.loadUsers()
        self.refreshTable()
        self.clearForm()
        self.showMessage(f"Registros cargados: {len(self.users)}.", False)

    def update(self):
        if self.selectedIdentifier is None:
            self.showMessage("Debe seleccionar un usuario de la tabla.", True)
            return
        identifier, name, email = self.readValues()
        try:
            self.validate(identifier, name, email, self.selectedIdentifier)
        except ValueError as error:
            self.showMessage(str(error), True)
            return

        for user in self.users:
            if user.identifier == self.selectedIdentifier:
                user.identifier = identifier
                user.name = name
                user.email = email
                break
        try:
            self.saveUsers()
        except OSError:
            self.showMessage("No se pudo escribir el archivo users.txt.", True)
            return
        self.refreshTable()
        self.clearForm()
        self.showMessage("Usuario actualizado correctamente.", False)

    def delete(self):
        if self.selectedIdentifier is None:
            self.showMessage("Debe seleccionar un usuario de la tabla.", True)
            return
        if not messagebox.askyesno(
            "Confirmar eliminación",
            "¿Desea eliminar el usuario seleccionado?",
            parent=self.root,
        ):
            return
        self.users = [
            user
            for user in self.users
            if user.identifier != self.selectedIdentifier
        ]
        try:
            self.saveUsers()
        except OSError:
            self.showMessage("No se pudo escribir el archivo users.txt.", True)
            return
        self.refreshTable()
        self.clearForm()
        self.showMessage("Usuario eliminado correctamente.", False)

    def selectRow(self, event):
        selection = self.table.selection()
        if not selection:
            return
        identifier = selection[0]
        for user in self.users:
            if user.identifier == identifier:
                self.selectedIdentifier = identifier
                self.identifierEntry.delete(0, tk.END)
                self.identifierEntry.insert(0, user.identifier)
                self.nameEntry.delete(0, tk.END)
                self.nameEntry.insert(0, user.name)
                self.emailEntry.delete(0, tk.END)
                self.emailEntry.insert(0, user.email)
                break

    def showMessage(self, message, isError):
        self.status.configure(text=message, fg="#b00020" if isError else "#1b5e20")


def main():
    root = tk.Tk()
    CrudApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
