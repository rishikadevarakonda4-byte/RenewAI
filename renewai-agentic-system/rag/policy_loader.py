"""Load policies from CSV and provide simple access helpers."""
import pandas as pd
from pathlib import Path

class PolicyLoader:
    def __init__(self, path: str):
        self.path = Path(path)
        self._df = None

    def load(self):
        self._df = pd.read_csv(self.path)
        return self._df

    def list_policies(self):
        if self._df is None:
            self.load()
        return self._df.to_dict(orient="records")
