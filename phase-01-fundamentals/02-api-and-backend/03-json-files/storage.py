import json
import csv
from pathlib import Path


def save_json(file: Path, data: list | dict) -> None:

    file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    file.write_text(
        json.dumps(
            data,
            indent=4,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )


def load_json(file: Path) -> list | dict:

    content = file.read_text(
        encoding="utf-8"
    )

    return json.loads(content)


def save_csv(
    file: Path,
    data: list[dict],
    fieldnames: list[str]
) -> None:

    file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with file.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fieldnames
        )

        writer.writeheader()

        writer.writerows(data)