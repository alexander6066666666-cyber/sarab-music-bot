from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def player():

    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("⏹ انهاء", callback_data="stop"),
                InlineKeyboardButton("⏭ تخطي", callback_data="skip")
            ],
            [
                InlineKeyboardButton("📢 القناة", url="https://t.me/xxxx7xi"),
                InlineKeyboardButton("👨‍💻 المطور", url="https://t.me/F6EER")
            ]
        ]
    )