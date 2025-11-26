"""Конфигурация модуля сбора правил."""

from pathlib import Path

# Базовые пути
BASE_DIR = Path(__file__).parent.parent.parent
DATA_DIR = BASE_DIR / "gymnastics_rules" / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
STRUCTURED_DATA_DIR = DATA_DIR / "structured"
OUTPUT_DIR = BASE_DIR / "output"

# Создание директорий
for directory in [RAW_DATA_DIR, STRUCTURED_DATA_DIR, OUTPUT_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# URL источников
FIG_BASE_URL = "https://www.gymnastics.sport"
FIG_RG_URL = f"{FIG_BASE_URL}/site/pages/disciplines/cat-detail.php?category=14"

VFHG_BASE_URL = "https://www.vfrsportgym.ru"
VFHG_DOCS_URL = f"{VFHG_BASE_URL}/dokumenty"

# Параметры парсинга
PARSE_TIMEOUT = 30  # секунды
MAX_RETRIES = 3
RETRY_DELAY = 5  # секунды

# Параметры логирования
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FILE = OUTPUT_DIR / "gymnastics_rules.log"

# Цикл правил
RULES_CYCLE = "2025-2028"

# Языки
SUPPORTED_LANGUAGES = ["ru", "en"]
DEFAULT_LANGUAGE = "ru"
