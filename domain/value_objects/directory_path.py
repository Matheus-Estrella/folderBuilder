from pathlib import Path


class DirectoryPath:

    @staticmethod
    def validate(
        value: str
    ) -> None:

        path = Path(value)

        if not path.exists():

            raise ValueError(
                f"Caminho não encontrado: {value}"
            )

        if not path.is_dir():

            raise ValueError(
                f"Não é um diretório: {value}"
            )