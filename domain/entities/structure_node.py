from dataclasses import dataclass, field
from typing import List


@dataclass
class StructureNode:
    name: str
    node_type: str
    children: List["StructureNode"] = field(default_factory=list)

    def is_directory(self) -> bool:
        return self.node_type == "directory"

    def is_file(self) -> bool:
        return self.node_type == "file"

    def add_child(self, child: "StructureNode") -> None:
        self.children.append(child)