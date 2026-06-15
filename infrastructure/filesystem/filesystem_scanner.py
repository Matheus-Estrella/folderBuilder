from pathlib import Path

from domain.entities.blueprint import Blueprint
from domain.entities.structure_node import StructureNode


class FileSystemScanner:

    def __init__(self, ignore_list):
        self._ignore_list = ignore_list

    def scan(
        self,
        root_directory: str
    ) -> Blueprint:

        root_path = Path(root_directory)

        root_node = self._scan_node(
            root_path
        )

        return Blueprint(root=root_node)

    def _scan_node(
        self,
        path: Path
    ) -> StructureNode:

        if path.is_file():

            return StructureNode(
                name=path.name,
                node_type="file"
            )

        node = StructureNode(
            name=path.name,
            node_type="directory"
        )

        children = sorted(
            path.iterdir(),
            key=lambda item: (
                not item.is_dir(),
                item.name.lower()
            )
        )

        for child in children:

            if self._ignore_list.contains(
                child.name
            ):
                continue

            node.add_child(
                self._scan_node(child)
            )

        return node