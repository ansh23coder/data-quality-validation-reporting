import pandas as pd
from pathlib import Path

def load_data(file_path):
    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(
            f"File does not Exist: {file_path}"
        )
    extension = file_path.suffix.lower()
    