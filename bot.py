import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, CommandObject
from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    WebAppInfo,
    MenuButtonWebApp,
)

BOT_TOKEN = "9119065945:AAG_melgAMroDZfmV6IBwyfwKVAvqLSjy3w"

# GitHub Pages saytingiz HTTPS havolasini shu yerga yozing:
WEBAPP_URL = "https://SIZNING_USERNAME.github.io/shashka/"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: types.Message, command: CommandObject):
    target_url = WEBAPP_URL
    if command.args:
        target_url = f"{WEBAPP_URL}?room={command.args}"

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🎮 Shashka o'ynash",
                    web_app=WebAppInfo(url=target_url),
                )
            ]
        ]
    )

    user_name = message.from_user.first_name if message.from_user else "O'yinchi"
    await message.answer(
        f"Salom, <b>{user_name}</b>! 👋\n\n"
        "<b>Liquid Glass Shashka</b> o'yiniga xush kelibsiz. "
        "O'yinni ochish uchun quyidagi tugmani bosing:",
        reply_markup=keyboard,
        parse_mode="HTML",
    )


async def main():
    await bot.delete_webhook(drop_pending_updates=True)

    # Chat pastki burchagidagi ko'k "O'ynash" menyu tugmasini avtomatik ulash
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(
            text="🎮 O'ynash",
            web_app=WebAppInfo(url=WEBAPP_URL),
        )
    )

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
