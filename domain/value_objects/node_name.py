class NodeName:

    INVALID_CHARACTERS = {
        "<",
        ">",
        ":",
        "\"",
        "|",
        "?",
        "*"
    }

    @classmethod
    def validate(
        cls,
        value: str
    ) -> None:

        if not value:
            raise ValueError(
                "Nome não pode ser vazio."
            )

        for character in cls.INVALID_CHARACTERS:

            if character in value:

                raise ValueError(
                    f"Nome inválido: {value}"
                )