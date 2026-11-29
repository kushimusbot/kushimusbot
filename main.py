
import os
from telegram.ext import Application, CommandHandler

TOKEN = os.getenv("BOT_TOKEN")

async def start(update, context):
    await update.message.reply_text("🎵 Ajay Music Bot Online!")

async def help_command(update, context):
    await update.message.reply_text("Use /start to start the bot.")

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("Ajay Music Bot is starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
