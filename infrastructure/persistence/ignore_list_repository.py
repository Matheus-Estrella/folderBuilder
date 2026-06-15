import json
from pathlib import Path

from domain.entities.ignore_list import IgnoreList


class IgnoreListRepository:

    FILE_NAME = "ignored_items.json"

    def load(self) -> IgnoreList:

        path = Path(self.FILE_NAME)

        if not path.exists():
            return IgnoreList.default()

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        return IgnoreList(
            items=set(data)
        )

    def save(
        self,
        ignore_list: IgnoreList
    ) -> None:

        with open(
            self.FILE_NAME,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                sorted(ignore_list.items),
                file,
                indent=2,
                ensure_ascii=False
            )