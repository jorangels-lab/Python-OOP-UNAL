import tkinter as tk


class Vendor:
    def __init__(self, name, lastNames, age):
        self.name = name
        self.lastNames = lastNames
        self.age = age

    def verifyAge(self, age):
        if age < 18:
            raise ValueError("El vendedor debe ser mayor de 18 años")
        if age < 0 or age > 120:
            raise ValueError("La edad no puede ser negativa ni mayor a 120")
        self.age = age

    def printInfo(self):
        return (
            f"Nombre: {self.name}\n"
            f"Apellidos: {self.lastNames}\n"
            f"Edad: {self.age}"
        )


class VendorWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Ejercicio 6.5 - Clase Vendedor")
        self.root.geometry("520x430")
        self.root.resizable(False, False)

        container = tk.Frame(root, padx=24, pady=20)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Registro de vendedor",
            font=("TkDefaultFont", 13, "bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 14))

        self.nameEntry = self.createField(container, 1, "Nombre:")
        self.lastNamesEntry = self.createField(container, 2, "Apellidos:")
        self.ageEntry = self.createField(container, 3, "Edad:")

        tk.Button(
            container,
            text="Verificar vendedor",
            command=self.register,
        ).grid(row=4, column=0, columnspan=2, sticky="ew", pady=(14, 10))

        self.result = tk.Label(
            container,
            text="Ingrese los datos del vendedor.",
            justify="left",
            anchor="w",
            wraplength=450,
        )
        self.result.grid(row=5, column=0, columnspan=2, sticky="w")

        self.nameEntry.focus_set()

    def createField(self, container, row, label):
        tk.Label(container, text=label).grid(row=row, column=0, sticky="w", pady=4)
        entry = tk.Entry(container, width=34)
        entry.grid(row=row, column=1, sticky="ew", padx=(12, 0), pady=4)
        container.grid_columnconfigure(1, weight=1)
        return entry

    def register(self):
        name = self.nameEntry.get().strip()
        lastNames = self.lastNamesEntry.get().strip()
        ageText = self.ageEntry.get().strip()

        if not name or not lastNames or not ageText:
            self.showMessage("Todos los campos son obligatorios.", True)
            return

        try:
            age = int(ageText)
            vendor = Vendor(name, lastNames, age)
            vendor.verifyAge(age)
        except ValueError as error:
            message = str(error)
            if not ageText.lstrip("-").isdigit():
                message = "La edad debe ser un número entero."
            self.showMessage(message, True)
            return

        self.showMessage(vendor.printInfo(), False)

    def showMessage(self, message, isError):
        self.result.configure(text=message, fg="#b00020" if isError else "#1b5e20")


def main():
    root = tk.Tk()
    VendorWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
