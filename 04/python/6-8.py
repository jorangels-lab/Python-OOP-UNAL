import os
import tkinter as tk
from tkinter import filedialog


class FileReaderWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Ejercicio 6.8 - Lectura de archivo")
        self.root.geometry("720x500")
        self.root.resizable(False, False)

        container = tk.Frame(root, padx=20, pady=16)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Lectura de un archivo de texto",
            font=("TkDefaultFont", 13, "bold"),
        ).pack(anchor="w")

        pathFrame = tk.Frame(container)
        pathFrame.pack(fill="x", pady=(12, 10))

        tk.Label(pathFrame, text="Archivo:").pack(side="left")
        self.pathEntry = tk.Entry(pathFrame)
        self.pathEntry.pack(side="left", fill="x", expand=True, padx=(10, 8))
        self.pathEntry.insert(
            0,
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "prueba.txt"),
        )

        tk.Button(
            pathFrame,
            text="Seleccionar",
            command=self.chooseFile,
        ).pack(side="left", padx=(0, 6))

        tk.Button(
            pathFrame,
            text="Leer archivo",
            command=self.readFile,
        ).pack(side="left")

        self.content = tk.Text(container, font=("TkFixedFont", 10), state="disabled")
        self.content.pack(fill="both", expand=True)

        self.status = tk.Label(container, text="Seleccione un archivo y presione Leer archivo.", anchor="w")
        self.status.pack(fill="x", pady=(8, 0))

    def chooseFile(self):
        path = filedialog.askopenfilename(
            title="Seleccionar archivo de texto",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
        )
        if path:
            self.pathEntry.delete(0, tk.END)
            self.pathEntry.insert(0, path)

    def readFile(self):
        path = self.pathEntry.get().strip()
        try:
            with open(path, "rb") as file:
                data = file.read()
            text = data.decode("utf-8")
        except OSError:
            self.showStatus("No se pudo leer el archivo. Verifique la ruta.", True)
            return
        except UnicodeDecodeError:
            self.showStatus("El archivo no está codificado en UTF-8.", True)
            return

        self.content.configure(state="normal")
        self.content.delete("1.0", tk.END)
        self.content.insert(tk.END, text)
        self.content.configure(state="disabled")
        self.showStatus(f"Archivo leído: {len(text.splitlines())} líneas.", False)

    def showStatus(self, message, isError):
        self.status.configure(text=message, fg="#b00020" if isError else "#1b5e20")


def main():
    root = tk.Tk()
    FileReaderWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
