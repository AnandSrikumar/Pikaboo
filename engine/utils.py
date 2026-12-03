import json

def read_config(path: str):
    with open(path, "r", encoding="utf-8") as file:
        config = json.load(file)
        return config