import tkinter as tk


class ExceptionTest:
    def __init__(self, root):
        self.root = root
        self.root.title("Ejercicio 6.4 - Prueba de excepciones")
        self.root.geometry("640x380")
        self.root.resizable(False, False)

        container = tk.Frame(root, padx=20, pady=18)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Resultado de la ejecución del método main",
            font=("TkDefaultFont", 12, "bold"),
        ).pack(anchor="w")

        self.output = tk.Text(
            container,
            width=58,
            height=10,
            font=("TkFixedFont", 10),
            state="disabled",
        )
        self.output.pack(fill="both", expand=True, pady=(10, 12))

        tk.Button(container, text="Ejecutar", command=self.run).pack(anchor="e")

        self.showLines(["Presione Ejecutar para ver la salida del programa."])

    def showLines(self, lines):
        self.output.configure(state="normal")
        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, "\n".join(lines))
        self.output.configure(state="disabled")

    def run(self):
        lines = []
        lines.append("Ingresando al primer try")
        try:
            quotient = 10000 / 0
            lines.append("Después de la división")
        except ZeroDivisionError:
            lines.append("División por cero")
        finally:
            lines.append("Ingresando al primer finally")

        lines.append("Ingresando al segundo try")
        try:
            target = None
            target.toString()
            lines.append("Imprimiendo objeto")
        except ZeroDivisionError:
            lines.append("División por cero")
        except Exception:
            lines.append("Ocurrió una excepción")
        finally:
            lines.append("Ingresando al segundo finally")

        self.showLines(lines)


def main():
    root = tk.Tk()
    ExceptionTest(root)
    root.mainloop()


if __name__ == "__main__":
    main()
