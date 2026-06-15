class NodeType:

    DIRECTORY = "directory"
    FILE = "file"

    @classmethod
    def validate(cls, value: str) -> None:

        if value not in [
            cls.DIRECTORY,
            cls.FILE
        ]:
            raise ValueError(
                f"Tipo inválido: {value}"
            )