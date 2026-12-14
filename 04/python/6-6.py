import math
import tkinter as tk


class NumericalCalculations:
    @staticmethod
    def neperianLogarithm(value):
        if value <= 0:
            raise ValueError("El valor debe ser positivo para calcular el logaritmo neperiano.")
        return math.log(value)

    @staticmethod
    def squareRoot(value):
        if value <= 0:
            raise ValueError("El valor debe ser positivo para calcular la raíz cuadrada.")
        return math.sqrt(value)


class CalculationsWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Ejercicio 6.6 - Cálculos numéricos")
        self.root.geometry("560x330")
        self.root.resizable(False, False)

        container = tk.Frame(root, padx=24, pady=20)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Cálculos numéricos",
            font=("TkDefaultFont", 13, "bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 6))

        tk.Label(
            container,
            text="Ingrese un valor numérico y seleccione la operación.",
        ).grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 14))

        tk.Label(container, text="Valor:").grid(row=2, column=0, sticky="w", pady=4)
        self.valueEntry = tk.Entry(container, width=26)
        self.valueEntry.grid(row=2, column=1, sticky="ew", padx=(12, 0), pady=4)
        container.grid_columnconfigure(1, weight=1)

        buttons = tk.Frame(container)
        buttons.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(14, 10))

        tk.Button(
            buttons,
            text="Logaritmo neperiano",
            command=self.calculateLogarithm,
        ).pack(side="left", expand=True, fill="x", padx=(0, 6))

        tk.Button(
            buttons,
            text="Raíz cuadrada",
            command=self.calculateSquareRoot,
        ).pack(side="left", expand=True, fill="x", padx=(6, 0))

        self.result = tk.Label(
            container,
            text="Esperando un valor.",
            justify="left",
            anchor="w",
            wraplength=480,
        )
        self.result.grid(row=4, column=0, columnspan=2, sticky="w")

        self.valueEntry.focus_set()

    def readValue(self):
        text = self.valueEntry.get().strip().replace(",", ".")
        if not text:
            raise ValueError("Debe ingresar un valor numérico.")
        try:
            return float(text)
        except ValueError:
            raise ValueError("El valor ingresado debe ser numérico.")

    def calculateLogarithm(self):
        try:
            result = NumericalCalculations.neperianLogarithm(self.readValue())
        except ValueError as error:
            self.showMessage(str(error), True)
            return
        self.showMessage(f"Logaritmo neperiano: {result:.6f}", False)

    def calculateSquareRoot(self):
        try:
            result = NumericalCalculations.squareRoot(self.readValue())
        except ValueError as error:
            self.showMessage(str(error), True)
            return
        self.showMessage(f"Raíz cuadrada: {result:.6f}", False)

    def showMessage(self, message, isError):
        self.result.configure(text=message, fg="#b00020" if isError else "#1b5e20")


def main():
    root = tk.Tk()
    CalculationsWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
