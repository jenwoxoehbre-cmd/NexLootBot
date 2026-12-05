
import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

from database import init_db, add_user, get_user

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

WEB_APP_URL = "https://jenwoxoehbre-cmd.github.io/NexLootBot/"

WELCOME = """
🚀 Добро пожаловать в NexLoot!

Твоя игровая вселенная наград и коллекций.

Выбирай, куда отправимся!
"""


def main_menu():
    keyboard = [
        [
            InlineKeyboardButton(
                "🚀 Открыть NexLoot",
                web_app=WebAppInfo(url=WEB_APP_URL)
            )
        ],
        [
            InlineKeyboardButton("👤 Профиль", callback_data="profile"),
            InlineKeyboardButton("📊 Статистика", callback_data="stats"),
        ],
        [
            InlineKeyboardButton("🎁 Кейсы", callback_data="cases"),
            InlineKeyboardButton("🎮 Игры", callback_data="games"),
        ],
        [
            InlineKeyboardButton("📋 Задания", callback_data="tasks"),
            InlineKeyboardButton("🎉 Бонусы", callback_data="bonuses"),
        ],
        [
            InlineKeyboardButton(
                "👥 Пригласить друзей",
                callback_data="referrals"
            ),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user:
        add_user(
            user.id,
            user.username,
            user.first_name
        )

    await update.message.reply_text(
        WELCOME,
        reply_markup=main_menu()
    )


async def menu_callback(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    user = query.from_user

    if user:
        add_user(
            user.id,
            user.username,
            user.first_name
        )

    if query.data == "home":
        await query.edit_message_text(
            WELCOME,
            reply_markup=main_menu()
        )
        return

    if query.data == "profile":
        user_data = get_user(user.id)

        if user_data:
            telegram_id, username, first_name, balance = user_data
        else:
            telegram_id = user.id
            username = user.username
            first_name = user.first_name
            balance = 0

        username_text = (
            f"@{username}" if username else "Не указан"
        )

        text = (
            "👤 ПРОФИЛЬ\n\n"
            f"Имя: {first_name or 'Пользователь'}\n"
            f"Username: {username_text}\n"
            f"Telegram ID: {telegram_id}\n"
            f"Баланс: {balance} NL\n\n"
            "Добро пожаловать в NexLoot!"
        )

    else:
        pages = {
            "stats": (
                "📊 СТАТИСТИКА\n\n"
                "Игр сыграно: 0\n"
                "Выигрышей: 0"
            ),
            "cases": (
                "🎁 КЕЙСЫ\n\n"
                "Скоро здесь появятся наши коллекции!"
            ),
            "games": (
                "🎮 ИГРЫ\n\n"
                "Скоро здесь появятся игровые режимы!"
            ),
            "tasks": (
                "📋 ЗАДАНИЯ\n\n"
                "Здесь будут задания и награды."
            ),
            "bonuses": (
                "🎉 БОНУСЫ\n\n"
                "Следи за новыми бонусами NexLoot!"
            ),
            "referrals": (
                "👥 РЕФЕРАЛЬНАЯ ПРОГРАММА\n\n"
                "Скоро здесь появится твоя ссылка приглашения."
            ),
        }

        text = pages.get(query.data, WELCOME)

    await query.edit_message_text(
        text,
        reply_markup=InlineKeyboardMarkup([
            [
                InlineKeyboardButton(
                    "⬅️ Главное меню",
                    callback_data="home"
                )
            ]
        ])
    )


def main():
    token = os.getenv("BOT_TOKEN")

    if not token:
        raise RuntimeError(
            "Не задан BOT_TOKEN в настройках сервера"
        )

    init_db()

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(menu_callback))

    logger.info("NexLoot запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()
