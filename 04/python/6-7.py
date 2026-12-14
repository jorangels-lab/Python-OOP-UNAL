import tkinter as tk


class Programmer:
    def __init__(self, name, lastNames):
        self.name = name
        self.lastNames = lastNames

    def fullName(self):
        return f"{self.name} {self.lastNames}"


class ProgrammingMarathonTeam:
    def __init__(self, name, university, language, size):
        if size < 2 or size > 3:
            raise ValueError("El tamaño del equipo debe estar entre 2 y 3.")
        self.name = name
        self.university = university
        self.language = language
        self.size = size
        self.programmers = []

    def isFull(self):
        return len(self.programmers) >= self.size

    def addProgrammer(self, programmer):
        self.validateText(programmer.name, "nombre")
        self.validateText(programmer.lastNames, "apellidos")
        if self.isFull():
            raise ValueError(
                "El equipo está completo, no se pueden añadir más programadores."
            )
        self.programmers.append(programmer)

    @staticmethod
    def validateText(value, field):
        if not value:
            raise ValueError(f"El campo {field} es obligatorio.")
        if any(character.isdigit() for character in value):
            raise ValueError(f"El campo {field} solo puede contener texto.")
        if len(value) >= 20:
            raise ValueError(
                f"El campo {field} debe tener menos de 20 caracteres."
            )


class TeamWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Ejercicio 6.7 - Equipo de maratón")
        self.root.geometry("820x470")
        self.root.resizable(False, False)

        self.team = None

        container = tk.Frame(root, padx=22, pady=18)
        container.pack(fill="both", expand=True)
        container.grid_columnconfigure(0, weight=1)
        container.grid_columnconfigure(1, weight=1)

        teamFrame = tk.LabelFrame(container, text="Datos del equipo", padx=16, pady=12)
        teamFrame.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        self.teamNameEntry = self.createField(teamFrame, 0, "Nombre:")
        self.universityEntry = self.createField(teamFrame, 1, "Universidad:")
        self.languageEntry = self.createField(teamFrame, 2, "Lenguaje:")

        tk.Label(teamFrame, text="Tamaño:").grid(row=3, column=0, sticky="w", pady=4)
        self.sizeSpinbox = tk.Spinbox(teamFrame, from_=2, to=3, width=28)
        self.sizeSpinbox.grid(row=3, column=1, sticky="ew", padx=(10, 0), pady=4)
        teamFrame.grid_columnconfigure(1, weight=1)

        tk.Button(
            teamFrame,
            text="Crear equipo",
            command=self.createTeam,
        ).grid(row=4, column=0, columnspan=2, sticky="ew", pady=(14, 0))

        programmerFrame = tk.LabelFrame(
            container, text="Programadores", padx=16, pady=12
        )
        programmerFrame.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        self.programmerNameEntry = self.createField(programmerFrame, 0, "Nombre:")
        self.programmerLastNamesEntry = self.createField(
            programmerFrame, 1, "Apellidos:"
        )

        tk.Button(
            programmerFrame,
            text="Añadir programador",
            command=self.addProgrammer,
        ).grid(row=2, column=0, columnspan=2, sticky="ew", pady=(14, 10))

        self.programmersList = tk.Listbox(programmerFrame, height=8)
        self.programmersList.grid(row=3, column=0, columnspan=2, sticky="nsew")
        programmerFrame.grid_columnconfigure(1, weight=1)
        programmerFrame.grid_rowconfigure(3, weight=1)

        self.status = tk.Label(
            container,
            text="Cree el equipo antes de añadir programadores.",
            anchor="w",
            justify="left",
            wraplength=760,
        )
        self.status.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(14, 0))

        self.teamNameEntry.focus_set()

    def createField(self, container, row, label):
        tk.Label(container, text=label).grid(row=row, column=0, sticky="w", pady=4)
        entry = tk.Entry(container, width=26)
        entry.grid(row=row, column=1, sticky="ew", padx=(10, 0), pady=4)
        return entry

    def createTeam(self):
        name = self.teamNameEntry.get().strip()
        university = self.universityEntry.get().strip()
        language = self.languageEntry.get().strip()

        if not name or not university or not language:
            self.showMessage("Todos los datos del equipo son obligatorios.", True)
            return

        try:
            size = int(self.sizeSpinbox.get())
            self.team = ProgrammingMarathonTeam(name, university, language, size)
        except ValueError as error:
            self.showMessage(str(error), True)
            return

        self.programmersList.delete(0, tk.END)
        self.showMessage(
            f"Equipo {self.team.name} creado. Capacidad: {self.team.size} programadores.",
            False,
        )

    def addProgrammer(self):
        if self.team is None:
            self.showMessage("Primero debe crear el equipo.", True)
            return

        name = self.programmerNameEntry.get().strip()
        lastNames = self.programmerLastNamesEntry.get().strip()

        try:
            programmer = Programmer(name, lastNames)
            self.team.addProgrammer(programmer)
        except ValueError as error:
            self.showMessage(str(error), True)
            return

        self.programmersList.insert(tk.END, programmer.fullName())
        self.programmerNameEntry.delete(0, tk.END)
        self.programmerLastNamesEntry.delete(0, tk.END)
        self.programmerNameEntry.focus_set()
        self.showMessage(
            f"Programador añadido. Registrados: {len(self.team.programmers)} de {self.team.size}.",
            False,
        )

    def showMessage(self, message, isError):
        self.status.configure(text=message, fg="#b00020" if isError else "#1b5e20")


def main():
    root = tk.Tk()
    TeamWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
