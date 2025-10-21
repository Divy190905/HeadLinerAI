import yaml
from pathlib import Path

class Config:
    def __init__(self, path: str = "pipeline/config.yaml"):
        with open(path, "r") as f:
            self.data = yaml.safe_load(f)

    def __getitem__(self, key):
        return self.data.get(key)

CONFIG = Config()
