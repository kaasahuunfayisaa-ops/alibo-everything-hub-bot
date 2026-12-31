import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("TELEGRAM_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👑 Baga nagaan dhuftan!\n"
        "ALIBO EVERYTHING HUB AI BOT 🌍\n\n"
        "Afaan Oromoo, English fi Afaan Amaaraa nan deeggera.\n"
        "Gaaffii barnootaa na gaafadhaa!"
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    answer = (
        "👑 ALIBO EVERYTHING HUB AI BOT\n\n"
        "Gaaffii kee fudhadheera!\n"
        "AI keenya yeroo gabaabaa keessatti siif deebisa."
    )

    await update.message.reply_text(answer)

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

    app.run_polling()

if __name__ == "__main__":
    main()
