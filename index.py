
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
            InlineKeyboardButton("👥 Пригласить друзей", callback_data="referrals"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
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

    pages = {
        "profile": "👤 ПРОФИЛЬ\n\nБаланс: 0 ⭐\nУровень: Новичок",
        "stats": "📊 СТАТИСТИКА\n\nИгр сыграно: 0\nВыигрышей: 0",
        "cases": "🎁 КЕЙСЫ\n\nСкоро здесь появятся наши коллекции!",
        "games": "🎮 ИГРЫ\n\nСкоро здесь появятся игровые режимы!",
        "tasks": "📋 ЗАДАНИЯ\n\nЗдесь будут задания и награды.",
        "bonuses": "🎉 БОНУСЫ\n\nСледи за новыми бонусами NexLoot!",
        "referrals": "👥 РЕФЕРАЛЬНАЯ ПРОГРАММА\n\nСкоро здесь появится твоя ссылка приглашения.",
    }

    if query.data == "home":
        await query.edit_message_text(
            WELCOME,
            reply_markup=main_menu()
        )
        return

    text = pages.get(query.data, WELCOME)

    await query.edit_message_text(
        text,
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("⬅️ Главное меню", callback_data="home")]
        ])
    )


def main():
    token = os.getenv("BOT_TOKEN")

    if not token:
        raise RuntimeError("Не задан BOT_TOKEN в настройках сервера")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(menu_callback))

    logger.info("NexLoot запущен!")
    app.run_polling()


if __name__ 
== "__main__":
    main()
