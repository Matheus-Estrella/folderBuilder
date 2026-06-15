import json

from domain.entities.blueprint import Blueprint
from domain.entities.structure_node import StructureNode
from domain.repositories.blueprint_repository import BlueprintRepository


class JsonBlueprintRepository(
    BlueprintRepository
):

    def save(
        self,
        blueprint: Blueprint,
        destination_file: str
    ) -> None:

        data = {
            "structure": self._node_to_dict(
                blueprint.root
            )
        }

        with open(
            destination_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=2,
                ensure_ascii=False
            )

    def load(
        self,
        source_file: str
    ) -> Blueprint:

        with open(
            source_file,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        root = self._dict_to_node(
            data["structure"]
        )

        return Blueprint(root)

    def _node_to_dict(
        self,
        node: StructureNode
    ) -> dict:

        result = {
            "name": node.name,
            "type": node.node_type
        }

        if node.children:

            result["children"] = [
                self._node_to_dict(child)
                for child in node.children
            ]

        return result

    def _dict_to_node(
        self,
        data: dict
    ) -> StructureNode:

        node = StructureNode(
            name=data["name"],
            node_type=data["type"]
        )

        for child in data.get(
            "children",
            []
        ):

            node.add_child(
                self._dict_to_node(child)
            )

        return node