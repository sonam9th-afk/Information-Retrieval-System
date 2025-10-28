import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

list_of_file = [
    "src/__init__.py",
    "src/helper.py",
    ".env",
    "requirements.txt",
    "setup.py",
    "app.py",
    "research/trials.ipynb",
    "test.py"
]

# create files and parent directories
for filepath in list_of_file:
    path = Path(filepath)
    if path.parent != Path('.'):
        path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        if path.suffix == '.ipynb':
            minimal_nb = '{"cells": [], "metadata": {}, "nbformat": 4, "nbformat_minor": 5}'
            path.write_text(minimal_nb, encoding='utf-8')
        else:
            path.touch()
        logging.info(f"Created: {path}")
    else:
        logging.info(f"Already exists: {path}")