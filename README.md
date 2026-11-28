
import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN is missing!")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "🎵 Welcome to Ajay Music Bot!\n\n"
        "Mujhe song ka naam bhejo.\n"
        "Main tumhari request receive karunga."
    )

@bot.message_handler(commands=["help"])
def help_command(message):
    bot.reply_to(
        message,
        "🎧 Ajay Music Bot\n\n"
        "Song ka naam bhejo.\n"
        "Available legal MP3 files jald add hongi."
    )

@bot.message_handler(func=lambda message: True)
def search_song(message):
    song = message.text.strip()

    if not song:
        bot.reply_to(message, "Song ka naam likho.")
        return

    bot.reply_to(
        message,
        f"🔎 Song request received: {song}\n\n"
        "MP3 search source abhi configure hona baaki hai."
    )

bot.infinity_polling()


