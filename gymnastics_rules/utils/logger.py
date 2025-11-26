"""Настройка логирования."""

import logging
import sys
from pathlib import Path
from ..config.settings import LOG_LEVEL, LOG_FORMAT, LOG_FILE


def setup_logger(name: str = "gymnastics_rules") -> logging.Logger:
    """
    Настройка логгера.

    Args:
        name: Имя логгера

    Returns:
        Настроенный логгер
    """
    logger = logging.getLogger(name)
    logger.setLevel(LOG_LEVEL)

    # Удаление существующих обработчиков
    logger.handlers.clear()

    # Форматтер
    formatter = logging.Formatter(LOG_FORMAT)

    # Консольный обработчик
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(LOG_LEVEL)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # Файловый обработчик
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(LOG_FILE, encoding='utf-8')
    file_handler.setLevel(LOG_LEVEL)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger
