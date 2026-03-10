import asyncio
import yt_dlp

from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from config import *
from assistant import call, start_assistant
from queue import add, next_song, clear
from buttons import player


bot = Client(
    "sarab_music_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)


@bot.on_message(filters.command("start"))
async def start(client, message):

    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "➕ اضف البوت للكروب",
                    url="https://t.me/yourbot?startgroup=true"
                )
            ],
            [
                InlineKeyboardButton("📢 القناة", url=CHANNEL),
                InlineKeyboardButton("👨‍💻 المطور", url=DEVELOPER)
            ]
        ]
    )

    text = f"""
🎧 {BOT_NAME}

بوت تشغيل الاغاني داخل الاتصال الصوتي

اكتب في الكروب:

شغل + اسم الاغنية

مثال
شغل حزين هواي

{OWNER}
"""

    await message.reply(text, reply_markup=keyboard)


@bot.on_message(filters.text & filters.group)
async def music(_, message):

    text = message.text

    if text.startswith("شغل"):

        query = text.replace("شغل","").strip()

        msg = await message.reply("🔎 جاري البحث...")

        ydl_opts = {"format":"bestaudio","quiet":True}

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:

            info = ydl.extract_info(f"ytsearch:{query}", download=False)

            video = info["entries"][0]

        url = video["url"]
        title = video["title"]
        thumb = video["thumbnail"]

        add(message.chat.id, url)

        song = next_song(message.chat.id)

        await call.join_group_call(
            message.chat.id,
            song
        )

        await message.reply_photo(
            photo=thumb,
            caption=f"🎵 يتم تشغيل:\n{title}",
            reply_markup=player()
        )


    elif text == "اسكت":

        clear(message.chat.id)

        await call.leave_group_call(message.chat.id)

        await message.reply("⏹ تم ايقاف الصوت")


    elif text == "تخطي":

        song = next_song(message.chat.id)

        if song:

            await call.change_stream(
                message.chat.id,
                song
            )

            await message.reply("⏭ تم تشغيل الاغنية التالية")

        else:

            await call.leave_group_call(message.chat.id)

            await message.reply("📭 انتهت قائمة التشغيل")


async def main():

    await bot.start()

    await start_assistant()

    print("SaRaB Music Bot Running")

    await bot.idle()


asyncio.run(main())