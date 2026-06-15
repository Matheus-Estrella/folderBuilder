from domain.entities.blueprint import Blueprint
from domain.repositories.blueprint_repository import BlueprintRepository


class ExportBlueprintUseCase:

    def __init__(
        self,
        scanner,
        repository: BlueprintRepository
    ):
        self._scanner = scanner
        self._repository = repository

    def execute(
        self,
        source_directory: str,
        destination_json: str
    ) -> None:

        blueprint: Blueprint = self._scanner.scan(
            source_directory
        )

        self._repository.save(
            blueprint,
            destination_json
        )