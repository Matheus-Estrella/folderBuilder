from abc import ABC, abstractmethod

from domain.entities.blueprint import Blueprint


class BlueprintRepository(ABC):

    @abstractmethod
    def save(
        self,
        blueprint: Blueprint,
        destination_file: str
    ) -> None:
        pass

    @abstractmethod
    def load(
        self,
        source_file: str
    ) -> Blueprint:
        pass