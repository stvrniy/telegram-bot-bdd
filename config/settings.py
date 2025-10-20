from dataclasses import dataclass, field
from typing import Set

@dataclass
class Settings:
    BOT_TOKEN: str = "8056743092:AAEPhwpz6dWVH4Go8HLGLBi1KBKR4es4SZE"  # Заміни на свій токен від @BotFather
    ADMIN_IDS: Set[int] = field(default_factory=lambda: {1341099303})  # Заміни на свій Telegram ID
    DATABASE_URL: str = "sqlite:///schedule.db"
    NOTIFICATION_INTERVAL_MINUTES: int = 15

settings = Settings()
