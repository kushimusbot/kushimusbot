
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
        "Song ka naam bhejo aur search shuru karo."
    )

@bot.message_handler(commands=["help"])
def help(message):
    bot.reply_to(
        message,
        "🎧 Ajay Music Bot\n"
        "Music search aur legal MP3 sharing jald available hogi."
    )

@bot.message_handler(func=lambda message: True)
def search(message):
    bot.reply_to(
        message,
        "🔎 Searching: " + message.text +
        "\n\nMusic search feature setup ho raha hai!"
    )

bot.infinity_polling()
