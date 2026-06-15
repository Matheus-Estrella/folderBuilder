from dataclasses import dataclass

from .structure_node import StructureNode


@dataclass
class Blueprint:
    root: StructureNode