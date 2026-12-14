import datetime
import tkinter as tk
from tkinter import ttk


class Room:
    def __init__(self, number):
        self.number = number
        self.pricePerDay = 120000 if number <= 5 else 160000
        self.guestName = None
        self.guestLastNames = None
        self.guestDocument = None
        self.checkIn = None

    def isAvailable(self):
        return self.checkIn is None

    def occupy(self, name, lastNames, document, checkIn):
        self.guestName = name
        self.guestLastNames = lastNames
        self.guestDocument = document
        self.checkIn = checkIn

    def release(self):
        self.guestName = None
        self.guestLastNames = None
        self.guestDocument = None
        self.checkIn = None

    def guestFullName(self):
        return f"{self.guestName} {self.guestLastNames}"


class Hotel:
    def __init__(self):
        self.rooms = [Room(number) for number in range(1, 11)]

    def getRoom(self, number):
        if number < 1 or number > len(self.rooms):
            raise ValueError("El número de habitación debe estar entre 1 y 10.")
        return self.rooms[number - 1]

    def availableCount(self):
        return sum(1 for room in self.rooms if room.isAvailable())


def parseDate(text):
    try:
        return datetime.datetime.strptime(text.strip(), "%d/%m/%Y").date()
    except ValueError:
        raise ValueError("La fecha debe tener el formato DD/MM/AAAA.")


class HotelWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Ejercicio 8.5 - Hotel")
        self.root.geometry("680x420")
        self.root.resizable(False, False)

        self.hotel = Hotel()
        self.roomListWindow = None
        self.createMenu()

        container = tk.Frame(root, padx=30, pady=24)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Gestión de habitaciones",
            font=("TkDefaultFont", 18, "bold"),
        ).pack(anchor="w")

        tk.Label(
            container,
            text="Administre el ingreso y la salida de los huéspedes del hotel.",
            justify="left",
        ).pack(anchor="w", pady=(6, 20))

        tk.Button(
            container,
            text="Consultar habitaciones",
            width=30,
            command=self.openRoomList,
        ).pack(anchor="w", pady=4)

        tk.Button(
            container,
            text="Salida de huéspedes",
            width=30,
            command=self.openCheckout,
        ).pack(anchor="w", pady=4)

        self.summary = tk.Label(container, text="")
        self.summary.pack(anchor="w", pady=(18, 0))
        self.updateSummary()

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
        hotelMenu = tk.Menu(menuBar, tearoff=0)
        hotelMenu.add_command(
            label="Consultar habitaciones", command=self.openRoomList
        )
        hotelMenu.add_command(
            label="Salida de huéspedes", command=self.openCheckout
        )
        hotelMenu.add_separator()
        hotelMenu.add_command(label="Salir", command=self.root.destroy)
        menuBar.add_cascade(label="Hotel", menu=hotelMenu)
        self.root.configure(menu=menuBar)

    def updateSummary(self):
        occupied = len(self.hotel.rooms) - self.hotel.availableCount()
        self.summary.configure(
            text=f"Habitaciones disponibles: {self.hotel.availableCount()}   Ocupadas: {occupied}"
        )

    def openRoomList(self):
        if self.roomListWindow is not None and self.roomListWindow.window.winfo_exists():
            self.roomListWindow.refresh()
            self.roomListWindow.window.lift()
            return
        self.roomListWindow = RoomListWindow(self)

    def openCheckout(self):
        CheckoutWindow(self)

    def showMessage(self, message, isError):
        self.status.configure(text=message, fg="#b00020" if isError else "#1b5e20")
        self.updateSummary()


class RoomListWindow:
    def __init__(self, parent):
        self.parent = parent
        self.window = tk.Toplevel(parent.root)
        self.window.title("Consultar habitaciones")
        self.window.geometry("640x520")
        self.window.resizable(False, False)
        self.window.transient(parent.root)

        container = tk.Frame(self.window, padx=20, pady=18)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Habitaciones del hotel",
            font=("TkDefaultFont", 13, "bold"),
        ).pack(anchor="w", pady=(0, 10))

        tableFrame = tk.Frame(container)
        tableFrame.pack(fill="both", expand=True)

        columns = ("number", "price", "status")
        self.table = ttk.Treeview(
            tableFrame, columns=columns, show="headings", height=10, selectmode="browse"
        )
        self.table.heading("number", text="Habitación")
        self.table.heading("price", text="Precio por día")
        self.table.heading("status", text="Estado")
        self.table.column("number", width=120, anchor="center")
        self.table.column("price", width=160, anchor="e")
        self.table.column("status", width=180, anchor="center")

        scrollbar = ttk.Scrollbar(
            tableFrame, orient="vertical", command=self.table.yview
        )
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.refresh()

        buttons = tk.Frame(container)
        buttons.pack(fill="x", pady=(12, 0))
        tk.Button(
            buttons,
            text="Ocupar habitación",
            command=self.selectRoom,
        ).pack(side="right", padx=(8, 0))
        tk.Button(buttons, text="Cerrar", command=self.window.destroy).pack(
            side="right"
        )

        self.message = tk.Label(
            container, text="", anchor="w", justify="left", wraplength=560
        )
        self.message.pack(fill="x", pady=(8, 0))

    def refresh(self):
        for item in self.table.get_children():
            self.table.delete(item)
        for room in self.parent.hotel.rooms:
            status = "Disponible" if room.isAvailable() else "No disponible"
            self.table.insert(
                "",
                tk.END,
                iid=str(room.number),
                values=(
                    room.number,
                    f"${room.pricePerDay:,.0f}",
                    status,
                ),
            )

    def selectRoom(self):
        selection = self.table.selection()
        if not selection:
            self.showMessage("Debe seleccionar una habitación.", True)
            return
        room = self.parent.hotel.rooms[int(selection[0]) - 1]
        if not room.isAvailable():
            self.showMessage(
                f"La habitación {room.number} está ocupada.", True
            )
            return
        GuestWindow(self, room)

    def showMessage(self, message, isError):
        self.message.configure(text=message, fg="#b00020" if isError else "#1b5e20")

    def guestRegistered(self, room):
        self.refresh()
        self.parent.updateSummary()
        self.showMessage(
            f"Huésped registrado en la habitación {room.number}.", False
        )


class GuestWindow:
    def __init__(self, parent, room):
        self.parent = parent
        self.room = room
        self.window = tk.Toplevel(parent.window)
        self.window.title("Registro de huésped")
        self.window.geometry("520x470")
        self.window.resizable(False, False)
        self.window.transient(parent.window)
        self.window.grab_set()

        container = tk.Frame(self.window, padx=22, pady=18)
        container.pack(fill="both", expand=True)
        container.grid_columnconfigure(1, weight=1)

        tk.Label(
            container,
            text=f"Registro de huésped - Habitación {room.number}",
            font=("TkDefaultFont", 12, "bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

        self.nameEntry = self.createField(container, 1, "Nombre:")
        self.lastNamesEntry = self.createField(container, 2, "Apellidos:")
        self.documentEntry = self.createField(container, 3, "Documento:")
        self.checkInEntry = self.createField(container, 4, "Fecha de ingreso:")

        tk.Label(
            container,
            text="Formato de fecha: DD/MM/AAAA",
            fg="#555555",
        ).grid(row=5, column=1, sticky="w", padx=(12, 0))

        self.message = tk.Label(
            container, text="", anchor="w", justify="left", wraplength=460
        )
        self.message.grid(row=6, column=0, columnspan=2, sticky="w", pady=(10, 6))

        buttons = tk.Frame(container)
        buttons.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(4, 0))
        tk.Button(buttons, text="Registrar", command=self.register).pack(
            side="right", padx=(8, 0)
        )
        tk.Button(buttons, text="Cancelar", command=self.window.destroy).pack(
            side="right"
        )

        self.nameEntry.focus_set()

    def createField(self, container, row, label):
        tk.Label(container, text=label).grid(row=row, column=0, sticky="w", pady=4)
        entry = tk.Entry(container, width=30)
        entry.grid(row=row, column=1, sticky="ew", padx=(12, 0), pady=4)
        return entry

    def register(self):
        name = self.nameEntry.get().strip()
        lastNames = self.lastNamesEntry.get().strip()
        document = self.documentEntry.get().strip()

        if not name or not lastNames or not document:
            self.showMessage("Todos los campos son obligatorios.", True)
            return
        if not document.isdigit():
            self.showMessage("El documento debe contener solo números.", True)
            return

        try:
            checkIn = parseDate(self.checkInEntry.get())
        except ValueError as error:
            self.showMessage(str(error), True)
            return

        self.room.occupy(name, lastNames, document, checkIn)
        self.parent.guestRegistered(self.room)
        self.window.destroy()

    def showMessage(self, message, isError):
        self.message.configure(text=message, fg="#b00020" if isError else "#1b5e20")


class CheckoutWindow:
    def __init__(self, parent):
        self.parent = parent
        self.window = tk.Toplevel(parent.root)
        self.window.title("Salida de huéspedes")
        self.window.geometry("480x330")
        self.window.resizable(False, False)
        self.window.transient(parent.root)

        container = tk.Frame(self.window, padx=24, pady=20)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="Salida de huéspedes",
            font=("TkDefaultFont", 13, "bold"),
        ).pack(anchor="w", pady=(0, 12))

        tk.Label(
            container,
            text="Ingrese el número de la habitación que se va a entregar.",
            justify="left",
        ).pack(anchor="w", pady=(0, 12))

        inputFrame = tk.Frame(container)
        inputFrame.pack(fill="x")
        tk.Label(inputFrame, text="Habitación:").pack(side="left")
        self.roomEntry = tk.Entry(inputFrame, width=10)
        self.roomEntry.pack(side="left", padx=(10, 8))
        tk.Button(
            inputFrame,
            text="Consultar",
            command=self.searchRoom,
        ).pack(side="left")

        self.message = tk.Label(
            container, text="", anchor="w", justify="left", wraplength=420
        )
        self.message.pack(fill="x", pady=(14, 0))

        self.roomEntry.focus_set()

    def searchRoom(self):
        text = self.roomEntry.get().strip()
        if not text.isdigit():
            self.showMessage("El número de habitación debe ser numérico.", True)
            return
        try:
            room = self.parent.hotel.getRoom(int(text))
        except ValueError as error:
            self.showMessage(str(error), True)
            return
        if room.isAvailable():
            self.showMessage(
                f"La habitación {room.number} no está ocupada.", True
            )
            return
        CheckoutDetailWindow(self, room)

    def showMessage(self, message, isError):
        self.message.configure(text=message, fg="#b00020" if isError else "#1b5e20")

    def checkoutCompleted(self, room, days, total):
        self.parent.updateSummary()
        self.showMessage(
            f"Habitación {room.number} disponible. Días: {days}. Total pagado: ${total:,.0f}.",
            False,
        )


class CheckoutDetailWindow:
    def __init__(self, parent, room):
        self.parent = parent
        self.room = room
        self.window = tk.Toplevel(parent.window)
        self.window.title("Registrar salida")
        self.window.geometry("560x470")
        self.window.resizable(False, False)
        self.window.transient(parent.window)
        self.window.grab_set()

        container = tk.Frame(self.window, padx=22, pady=18)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text=f"Habitación {room.number}",
            font=("TkDefaultFont", 13, "bold"),
        ).pack(anchor="w")

        details = (
            f"Huésped: {room.guestFullName()}\n"
            f"Documento: {room.guestDocument}\n"
            f"Fecha de ingreso: {room.checkIn.strftime('%d/%m/%Y')}\n"
            f"Precio por día: ${room.pricePerDay:,.0f}"
        )
        tk.Label(container, text=details, justify="left", anchor="w").pack(
            fill="x", pady=(10, 14)
        )

        dateFrame = tk.Frame(container)
        dateFrame.pack(fill="x")
        tk.Label(dateFrame, text="Fecha de salida:").pack(side="left")
        self.checkOutEntry = tk.Entry(dateFrame, width=16)
        self.checkOutEntry.pack(side="left", padx=(10, 8))
        tk.Label(dateFrame, text="DD/MM/AAAA", fg="#555555").pack(side="left")

        tk.Button(
            container,
            text="Calcular total",
            command=self.calculate,
        ).pack(anchor="w", pady=(14, 8))

        self.result = tk.Label(
            container, text="", anchor="w", justify="left", wraplength=500
        )
        self.result.pack(fill="x")

        self.registerButton = tk.Button(
            container,
            text="Registrar salida",
            command=self.registerExit,
            state="disabled",
        )
        self.registerButton.pack(anchor="e", pady=(16, 0))

        self.days = None
        self.total = None

    def calculate(self):
        try:
            checkOut = parseDate(self.checkOutEntry.get())
        except ValueError as error:
            self.showMessage(str(error), True)
            self.registerButton.configure(state="disabled")
            return
        if checkOut <= self.room.checkIn:
            self.showMessage(
                "La fecha de salida debe ser mayor a la fecha de ingreso.", True
            )
            self.registerButton.configure(state="disabled")
            return

        self.days = (checkOut - self.room.checkIn).days
        self.total = self.days * self.room.pricePerDay
        self.showMessage(
            f"Días de alojamiento: {self.days}\nTotal a pagar: ${self.total:,.0f}",
            False,
        )
        self.registerButton.configure(state="normal")

    def registerExit(self):
        if self.days is None or self.total is None:
            return
        self.room.release()
        self.parent.checkoutCompleted(self.room, self.days, self.total)
        self.window.destroy()

    def showMessage(self, message, isError):
        self.result.configure(text=message, fg="#b00020" if isError else "#1b5e20")


def main():
    root = tk.Tk()
    HotelWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
