from pathlib import Path
from .settings import settings

def get_data_dir() -> Path:
    return Path(settings.DATA_DIR)

def get_raw_dir() -> Path:
    return Path(settings.RAW_DIR)

def get_chunks_path() -> Path:
    return Path(settings.CHUNK_DIR)
