from pathlib import Path

from domain.entities.blueprint import Blueprint
from domain.entities.structure_node import StructureNode


class FileSystemBuilder:

    def build(
        self,
        blueprint: Blueprint,
        destination: str
    ) -> None:

        root = Path(destination)

        self._create_node(
            blueprint.root,
            root
        )

    def _create_node(
        self,
        node: StructureNode,
        parent: Path
    ) -> None:

        current = parent / node.name

        if node.is_directory():

            current.mkdir(
                parents=True,
                exist_ok=True
            )

            for child in node.children:

                self._create_node(
                    child,
                    current
                )

            return

        current.touch(
            exist_ok=True
        )