import os
import tkinter as tk
from tkinter import filedialog, ttk

POSITIONS = ("DIRECTIVO", "ESTRATEGICO", "OPERATIVO")
GENDERS = ("Masculino", "Femenino")


class Employee:
    def __init__(
        self,
        name,
        lastNames,
        position,
        gender,
        dailySalary,
        daysWorked,
        otherIncome,
        healthPayments,
        pensionContribution,
    ):
        self.name = name
        self.lastNames = lastNames
        self.position = position
        self.gender = gender
        self.dailySalary = dailySalary
        self.daysWorked = daysWorked
        self.otherIncome = otherIncome
        self.healthPayments = healthPayments
        self.pensionContribution = pensionContribution

    def monthlySalary(self):
        return (
            self.daysWorked * self.dailySalary
            + self.otherIncome
            - self.healthPayments
            - self.pensionContribution
        )


class Payroll:
    def __init__(self):
        self.employees = []

    def addEmployee(self, employee):
        self.employees.append(employee)

    def totalPayroll(self):
        return sum(employee.monthlySalary() for employee in self.employees)

    def saveToFolder(self, folder):
        path = os.path.join(folder, "Nomina.txt")
        with open(path, "w", encoding="utf-8") as file:
            for employee in self.employees:
                file.write(f"Nombre: {employee.name}\n")
                file.write(f"Apellidos: {employee.lastNames}\n")
                file.write(f"Cargo: {employee.position}\n")
                file.write(f"Género: {employee.gender}\n")
                file.write(f"Salario por día: {employee.dailySalary:.2f}\n")
                file.write(f"Días trabajados: {employee.daysWorked}\n")
                file.write(f"Otros ingresos: {employee.otherIncome:.2f}\n")
                file.write(f"Pagos por salud: {employee.healthPayments:.2f}\n")
                file.write(f"Aporte pensiones: {employee.pensionContribution:.2f}\n")
                file.write(f"Sueldo mensual: {employee.monthlySalary():.2f}\n\n")
            file.write(f"Total nómina: {self.totalPayroll():.2f}\n")
        return path


class PayrollWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Ejercicio 8.4 - Nómina de empleados")
        self.root.geometry("680x400")
        self.root.resizable(False, False)

        self.payroll = Payroll()
        self.createMenu()

        container = tk.Frame(root, padx=30, pady=24)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Nómina de la empresa",
            font=("TkDefaultFont", 18, "bold"),
        ).pack(anchor="w")

        tk.Label(
            container,
            text="Registre los empleados, calcule la nómina y guarde el archivo de texto.",
            justify="left",
        ).pack(anchor="w", pady=(6, 20))

        tk.Button(
            container,
            text="Agregar empleado",
            width=28,
            command=self.openAddWindow,
        ).pack(anchor="w", pady=4)

        tk.Button(
            container,
            text="Calcular nómina",
            width=28,
            command=self.openPayrollWindow,
        ).pack(anchor="w", pady=4)

        tk.Button(
            container,
            text="Guardar archivo",
            width=28,
            command=self.saveFile,
        ).pack(anchor="w", pady=4)

        self.employeeCount = tk.Label(container, text="Empleados registrados: 0")
        self.employeeCount.pack(anchor="w", pady=(18, 0))

        self.status = tk.Label(
            container,
            text="Seleccione una opción del menú para comenzar.",
            anchor="w",
            justify="left",
            wraplength=600,
        )
        self.status.pack(fill="x", pady=(6, 0))

    def createMenu(self):
        menuBar = tk.Menu(self.root)
        payrollMenu = tk.Menu(menuBar, tearoff=0)
        payrollMenu.add_command(
            label="Agregar empleado", command=self.openAddWindow
        )
        payrollMenu.add_command(
            label="Calcular nómina", command=self.openPayrollWindow
        )
        payrollMenu.add_command(label="Guardar archivo", command=self.saveFile)
        payrollMenu.add_separator()
        payrollMenu.add_command(label="Salir", command=self.root.destroy)
        menuBar.add_cascade(label="Nómina", menu=payrollMenu)
        self.root.configure(menu=menuBar)

    def openAddWindow(self):
        AddEmployeeWindow(self)

    def openPayrollWindow(self):
        PayrollTableWindow(self)

    def addEmployee(self, employee):
        self.payroll.addEmployee(employee)
        self.employeeCount.configure(
            text=f"Empleados registrados: {len(self.payroll.employees)}"
        )
        self.showMessage(
            f"Empleado {employee.name} {employee.lastNames} registrado correctamente.",
            False,
        )

    def saveFile(self):
        if not self.payroll.employees:
            self.showMessage("No hay empleados registrados para guardar.", True)
            return
        folder = filedialog.askdirectory(title="Seleccionar carpeta para Nomina.txt")
        if not folder:
            return
        try:
            path = self.payroll.saveToFolder(folder)
        except OSError:
            self.showMessage("No se pudo escribir el archivo en la carpeta.", True)
            return
        self.showMessage(f"Archivo guardado en {path}", False)

    def showMessage(self, message, isError):
        self.status.configure(text=message, fg="#b00020" if isError else "#1b5e20")


class AddEmployeeWindow:
    def __init__(self, parent):
        self.parent = parent
        self.window = tk.Toplevel(parent.root)
        self.window.title("Agregar empleado")
        self.window.geometry("560x540")
        self.window.resizable(False, False)
        self.window.transient(parent.root)
        self.window.grab_set()

        container = tk.Frame(self.window, padx=22, pady=18)
        container.pack(fill="both", expand=True)
        container.grid_columnconfigure(1, weight=1)

        tk.Label(
            container,
            text="Datos del empleado",
            font=("TkDefaultFont", 13, "bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

        self.nameEntry = self.createField(container, 1, "Nombre:")
        self.lastNamesEntry = self.createField(container, 2, "Apellidos:")

        tk.Label(container, text="Cargo:").grid(row=3, column=0, sticky="nw", pady=4)
        self.positionList = tk.Listbox(container, height=3, exportselection=False)
        for position in POSITIONS:
            self.positionList.insert(tk.END, position)
        self.positionList.grid(row=3, column=1, sticky="ew", padx=(12, 0), pady=4)

        tk.Label(container, text="Género:").grid(row=4, column=0, sticky="w", pady=4)
        genderFrame = tk.Frame(container)
        genderFrame.grid(row=4, column=1, sticky="w", padx=(12, 0), pady=4)
        self.genderValue = tk.StringVar(value="")
        for gender in GENDERS:
            tk.Radiobutton(
                genderFrame,
                text=gender,
                value=gender,
                variable=self.genderValue,
            ).pack(side="left", padx=(0, 12))

        self.dailySalaryEntry = self.createField(container, 5, "Salario por día:")
        self.daysSpinbox = self.createField(container, 6, "Días trabajados:", spinbox=True)
        self.otherIncomeEntry = self.createField(container, 7, "Otros ingresos:")
        self.healthEntry = self.createField(container, 8, "Pagos por salud:")
        self.pensionEntry = self.createField(container, 9, "Aporte pensiones:")

        self.message = tk.Label(
            container, text="", anchor="w", justify="left", wraplength=480
        )
        self.message.grid(row=10, column=0, columnspan=2, sticky="w", pady=(10, 6))

        buttons = tk.Frame(container)
        buttons.grid(row=11, column=0, columnspan=2, sticky="ew", pady=(4, 0))
        tk.Button(buttons, text="Guardar", command=self.save).pack(
            side="right", padx=(8, 0)
        )
        tk.Button(buttons, text="Cancelar", command=self.window.destroy).pack(
            side="right"
        )

        self.nameEntry.focus_set()

    def createField(self, container, row, label, spinbox=False):
        tk.Label(container, text=label).grid(row=row, column=0, sticky="w", pady=4)
        if spinbox:
            widget = tk.Spinbox(container, from_=1, to=31, width=30)
        else:
            widget = tk.Entry(container, width=32)
        widget.grid(row=row, column=1, sticky="ew", padx=(12, 0), pady=4)
        return widget

    def readFloat(self, entry, field):
        text = entry.get().strip().replace(",", ".")
        if not text:
            raise ValueError(f"El campo {field} es obligatorio.")
        try:
            value = float(text)
        except ValueError:
            raise ValueError(f"El campo {field} debe ser numérico.")
        if value < 0:
            raise ValueError(f"El campo {field} no puede ser negativo.")
        return value

    def save(self):
        name = self.nameEntry.get().strip()
        lastNames = self.lastNamesEntry.get().strip()
        if not name or not lastNames:
            self.showMessage("Nombre y apellidos son obligatorios.", True)
            return

        selection = self.positionList.curselection()
        if not selection:
            self.showMessage("Debe seleccionar un cargo.", True)
            return
        position = POSITIONS[selection[0]]

        gender = self.genderValue.get()
        if not gender:
            self.showMessage("Debe seleccionar un género.", True)
            return

        try:
            dailySalary = self.readFloat(self.dailySalaryEntry, "salario por día")
            otherIncome = self.readFloat(self.otherIncomeEntry, "otros ingresos")
            healthPayments = self.readFloat(self.healthEntry, "pagos por salud")
            pensionContribution = self.readFloat(
                self.pensionEntry, "aporte pensiones"
            )
            daysWorked = int(self.daysSpinbox.get())
            if daysWorked < 1 or daysWorked > 31:
                raise ValueError("Los días trabajados deben estar entre 1 y 31.")
        except ValueError as error:
            self.showMessage(str(error), True)
            return

        employee = Employee(
            name,
            lastNames,
            position,
            gender,
            dailySalary,
            daysWorked,
            otherIncome,
            healthPayments,
            pensionContribution,
        )
        self.parent.addEmployee(employee)
        self.window.destroy()

    def showMessage(self, message, isError):
        self.message.configure(text=message, fg="#b00020" if isError else "#1b5e20")


class PayrollTableWindow:
    def __init__(self, parent):
        self.window = tk.Toplevel(parent.root)
        self.window.title("Cálculo de la nómina")
        self.window.geometry("720x430")
        self.window.resizable(False, False)
        self.window.transient(parent.root)

        container = tk.Frame(self.window, padx=20, pady=18)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Nómina de la empresa",
            font=("TkDefaultFont", 13, "bold"),
        ).pack(anchor="w", pady=(0, 10))

        tableFrame = tk.Frame(container)
        tableFrame.pack(fill="both", expand=True)

        columns = ("name", "lastNames", "salary")
        self.table = ttk.Treeview(
            tableFrame, columns=columns, show="headings", height=10
        )
        self.table.heading("name", text="Nombre")
        self.table.heading("lastNames", text="Apellidos")
        self.table.heading("salary", text="Sueldo")
        self.table.column("name", width=200)
        self.table.column("lastNames", width=220)
        self.table.column("salary", width=160, anchor="e")

        scrollbar = ttk.Scrollbar(
            tableFrame, orient="vertical", command=self.table.yview
        )
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for employee in parent.payroll.employees:
            self.table.insert(
                "",
                tk.END,
                values=(
                    employee.name,
                    employee.lastNames,
                    f"${employee.monthlySalary():,.0f}",
                ),
            )

        tk.Label(
            container,
            text=f"Total nómina: ${parent.payroll.totalPayroll():,.0f}",
            font=("TkDefaultFont", 12, "bold"),
            anchor="e",
        ).pack(fill="x", pady=(12, 0))

        if not parent.payroll.employees:
            tk.Label(
                container,
                text="No hay empleados registrados.",
                fg="#b00020",
                anchor="w",
            ).pack(fill="x", pady=(8, 0))


def main():
    root = tk.Tk()
    PayrollWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
