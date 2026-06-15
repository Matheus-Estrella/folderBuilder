from dataclasses import dataclass, field


@dataclass
class IgnoreList:

    items: set[str] = field(default_factory=set)

    def add(self, name: str) -> None:
        self.items.add(name)

    def remove(self, name: str) -> None:
        self.items.discard(name)

    def contains(self, name: str) -> bool:
        return name in self.items

    @classmethod
    def default(cls):
        from domain.value_objects.ignored_names import IgnoredNames

        return cls(
            items=set(IgnoredNames.DEFAULT)
        )