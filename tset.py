import tkinter as tk
from tkinter import ttk


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("My Application")
        self.geometry("600x400")
        self.minsize(400, 300)

        main = ttk.Frame(self, padding=24)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="Welcome", font=("Segoe UI", 24, "bold")).pack(anchor="w")
        ttk.Label(main, text="Python UI application", foreground="#666666").pack(anchor="w", pady=(4, 24))

        self.name = tk.StringVar()
        ttk.Label(main, text="Name").pack(anchor="w")
        ttk.Entry(main, textvariable=self.name).pack(fill="x", pady=(6, 16))

        buttons = ttk.Frame(main)
        buttons.pack(fill="x")
        ttk.Button(buttons, text="Submit", command=self.submit).pack(side="right")

        self.status = tk.StringVar()
        ttk.Label(main, textvariable=self.status).pack(anchor="w", pady=(16, 0))

    def submit(self):
        name = self.name.get().strip()
        self.status.set(f"Hello, {name}!" if name else "Please enter your name.")


if __name__ == "__main__":
    App().mainloop()
