import json
from models import *
def load_data(filename: str) -> LibraryData:
    try: 
        with open(filename, 'r', encoding='utf-8') as f:
            data_dict = json.load(f)
        return LibraryData(**data_dict)
    except FileNotFoundError:
        return LibraryData(books=[], users=[])

def save_data(data: LibraryData, filename: str) -> None: 
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data.model_dump(), f, indent=2, ensure_ascii=False)