import tkinter as tk

from tkinter import filedialog
from tkinter import messagebox

from application.use_cases.export_blueprint_use_case import (
    ExportBlueprintUseCase
)

from application.use_cases.build_blueprint_use_case import (
    BuildBlueprintUseCase
)

from infrastructure.filesystem.filesystem_scanner import (
    FileSystemScanner
)

from infrastructure.filesystem.filesystem_builder import (
    FileSystemBuilder
)

from infrastructure.persistence.json_blueprint_repository import (
    JsonBlueprintRepository
)

from infrastructure.persistence.ignore_list_repository import (
    IgnoreListRepository
)

from presentation.tkinter.ignore_window import (
    IgnoreWindow
)


class MainWindow:

    def __init__(self):

        self.repository = (
            JsonBlueprintRepository()
        )

        self.ignore_repository = (
            IgnoreListRepository()
        )

        self.ignore_list = (
            self.ignore_repository.load()
        )

        self.scanner = (
            FileSystemScanner(
                self.ignore_list
            )
        )

        self.builder = (
            FileSystemBuilder()
        )

        self.export_use_case = (
            ExportBlueprintUseCase(
                self.scanner,
                self.repository
            )
        )

        self.build_use_case = (
            BuildBlueprintUseCase(
                self.repository,
                self.builder
            )
        )

        self.root = tk.Tk()

        self.root.title(
            "Folder Builder"
        )

        self.root.geometry(
            "700x500"
        )

        self.root.resizable(
            False,
            False
        )

        self._build_screen()

    def _build_screen(self):

        title = tk.Label(
            self.root,
            text="Folder Builder",
            font=("Arial", 18, "bold")
        )

        title.pack(
            pady=20
        )

        export_button = tk.Button(
            self.root,
            text="Exportar Blueprint",
            width=30,
            height=2,
            command=self.export_blueprint
        )

        export_button.pack(
            pady=20
        )

        build_button = tk.Button(
            self.root,
            text="Construir Blueprint",
            width=30,
            height=2,
            command=self.build_blueprint
        )

        build_button.pack(
            pady=20
        )

        ignore_button = tk.Button(
            self.root,
            text="Gerenciar Itens Ignorados",
            width=30,
            height=2,
            command=self.manage_ignored
        )

        ignore_button.pack(
            pady=20
        )

    def export_blueprint(self):

        source_directory = (
            filedialog.askdirectory(
                title="Selecione uma pasta"
            )
        )

        if not source_directory:
            return

        destination_file = (
            filedialog.asksaveasfilename(
                title="Salvar JSON",
                defaultextension=".json",
                filetypes=[
                    (
                        "JSON",
                        "*.json"
                    )
                ]
            )
        )

        if not destination_file:
            return

        try:

            self.export_use_case.execute(
                source_directory,
                destination_file
            )

            messagebox.showinfo(
                "Sucesso",
                "Blueprint exportado."
            )

        except Exception as error:

            messagebox.showerror(
                "Erro",
                str(error)
            )

    def build_blueprint(self):

        source_json = (
            filedialog.askopenfilename(
                title="Selecione JSON",
                filetypes=[
                    (
                        "JSON",
                        "*.json"
                    )
                ]
            )
        )

        if not source_json:
            return

        destination_directory = (
            filedialog.askdirectory(
                title="Selecione destino"
            )
        )

        if not destination_directory:
            return

        try:

            self.build_use_case.execute(
                source_json,
                destination_directory
            )

            messagebox.showinfo(
                "Sucesso",
                "Estrutura criada."
            )

        except Exception as error:

            messagebox.showerror(
                "Erro",
                str(error)
            )

    def manage_ignored(self):

        IgnoreWindow()

    def run(self):

        self.root.mainloop()