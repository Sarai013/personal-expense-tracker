import json
from dataclasses import asdict, is_dataclass


def serialize(value):
    if is_dataclass(value):
        return asdict(value)
    if isinstance(value, list):
        return [serialize(item) for item in value]
    return value


class Presenter:
    def __init__(self, output_format="text"):
        self.output_format = output_format

    def show(self, data):
        data = serialize(data)

        if self.output_format == "json":
            print(
                json.dumps(
                    data,
                    ensure_ascii=False,
                    indent=2,
                    default=str,
                )
            )
            return

        if isinstance(data, list):
            if not data:
                print("No hay registros.")
            for item in data:
                self.show(item)
                print("-" * 40)
        elif isinstance(data, dict):
            for key, value in data.items():
                print(f"{key}: {value}")
        else:
            print(data)
