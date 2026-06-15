import tkinter as tk
from tkinter import filedialog

from infrastructure.persistence.ignore_list_repository import (
    IgnoreListRepository
)


class IgnoreWindow:

    def __init__(self):

        self.repository = (
            IgnoreListRepository()
        )

        self.ignore_list = (
            self.repository.load()
        )

        self.window = tk.Toplevel()

        self.window.title(
            "Itens Ignorados"
        )

        self.window.geometry(
            "500x400"
        )

        self.listbox = tk.Listbox(
            self.window
        )

        self.listbox.pack(
            fill="both",
            expand=True
        )

        self.refresh()

        tk.Button(
            self.window,
            text="Adicionar Pasta",
            command=self.add_folder
        ).pack()

        tk.Button(
            self.window,
            text="Adicionar Arquivo",
            command=self.add_file
        ).pack()

    def refresh(self):

        self.listbox.delete(
            0,
            tk.END
        )

        for item in sorted(
            self.ignore_list.items
        ):
            self.listbox.insert(
                tk.END,
                item
            )

    def add_folder(self):

        folder = filedialog.askdirectory()

        if not folder:
            return

        name = folder.split("/")[-1]

        self.ignore_list.add(
            name
        )

        self.repository.save(
            self.ignore_list
        )

        self.refresh()

    def add_file(self):

        file = filedialog.askopenfilename()

        if not file:
            return

        name = file.split("/")[-1]

        self.ignore_list.add(
            name
        )

        self.repository.save(
            self.ignore_list
        )

        self.refresh()