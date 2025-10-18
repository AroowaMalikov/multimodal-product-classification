from pathlib import Path

class Config:
    DATA_DIR = Path("data")
    IMAGE_DIR = DATA_DIR / "images"
    NUM_CLASSES = 11
    MAX_FEATURES = 10000
    NGRAM_RANGE = (1, 2)
    ITERATIONS = 1000
    EARLY_STOPPING_ROUNDS = 200
    VERBOSE = 100
