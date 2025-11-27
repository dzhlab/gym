"""Конфигурация pytest."""

import pytest
import sys
from pathlib import Path

# Добавление корневой директории в путь
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))
