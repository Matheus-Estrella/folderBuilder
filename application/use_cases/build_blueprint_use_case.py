from domain.entities.blueprint import Blueprint
from domain.repositories.blueprint_repository import BlueprintRepository


class BuildBlueprintUseCase:

    def __init__(
        self,
        repository: BlueprintRepository,
        builder
    ):
        self._repository = repository
        self._builder = builder

    def execute(
        self,
        source_json: str,
        destination_directory: str
    ) -> None:

        blueprint: Blueprint = self._repository.load(
            source_json
        )

        self._builder.build(
            blueprint,
            destination_directory
        )