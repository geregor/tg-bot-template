"""Конфигурация бота: читает .env, валидирует обязательные поля."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    bot_token: str
    admin_id: int
    log_level: str


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "").strip()
    admin = os.getenv("ADMIN_ID", "0").strip()
    if not token or token == "1234567890:AAAA...your_token_here...":
        raise SystemExit(
            "BOT_TOKEN не задан. Скопируйте .env.example в .env и укажите токен бота "
            "(получить можно у @BotFather в Telegram)."
        )
    if not admin.isdigit():
        raise SystemExit("ADMIN_ID должен быть числом (telegram id администратора).")
    return Config(
        bot_token=token,
        admin_id=int(admin),
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
    )