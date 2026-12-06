# Шаблон Telegram-бота на aiogram 3

Готовый стартовый проект для Telegram-бота: команды, многошаговый диалог (FSM), inline- и reply-кнопки, Docker для деплоя. Берите как основу под заказ или свой проект — структура понятная, секреты вынесены в `.env`.

## Что внутри

- `bot/__main__.py` — точка входа (long polling)
- `bot/config.py` — загрузка и валидация настроек из `.env`
- `bot/states.py` — FSM-состояния (пример: регистрация «имя → возраст → подтверждение»)
- `bot/keyboards.py` — inline- и reply-клавиатуры
- `bot/handlers/commands.py` — /start, /help
- `bot/handlers/registration.py` — пример диалога с состояниями и callback-кнопками
- `Dockerfile` + `docker-compose.yml` — сборка и запуск одной командой

## Стек

Python 3.12, [aiogram 3.x](https://docs.aiogram.dev/) (асинхронный фреймворк), Docker.

## Запуск без Docker

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows (на Linux: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env         # и впишите свой BOT_TOKEN от @BotFather
python -m bot
```

## Запуск через Docker

```bash
cp .env.example .env           # заполните BOT_TOKEN и ADMIN_ID
docker compose up -d --build
docker compose logs -f         # смотреть логи
```

## Как дорабатывать под задачу

1. Свой токен — в `.env` (`BOT_TOKEN`).
2. Менять/добавлять команды — `bot/handlers/commands.py`.
3. Диалоги с шагами (анкеты, заказы, оплата) — `bot/states.py` + хендлеры по образцу `registration.py`.
4. Для продакшена замените `MemoryStorage` на Redis-хранилище FSM (в aiogram есть готовое).

## Заметки

- Хранилище состояний в памяти: при перезапуске незавершённые анкеты сбрасываются. Для боевого бота подключите Redis.
- Бот работает на long polling — вебхук и домен не нужны, сервер не требуется (подойдёт любой VPS или домашняя машина).