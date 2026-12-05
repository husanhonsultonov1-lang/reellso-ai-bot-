
import os
import logging

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

MENU = ReplyKeyboardMarkup(
    [
        ["🎨 Multfilm video", "🎬 Realistik video"],
        ["🖼 Rasmdan video", "📁 Videolarim"],
    ],
    resize_keyboard=True
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["mode"] = None

    await update.message.reply_text(
        "Salom! REELSO AI botiga xush kelibsiz! 🤖\n\n"
        "Men orqali AI video yaratishga tayyorlanishingiz mumkin.\n"
        "Kerakli bo‘limni tanlang:",
        reply_markup=MENU
    )


async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    text = update.message.text

    if text == "🎨 Multfilm video":
        context.user_data["mode"] = "cartoon"
        await update.message.reply_text(
            "🎨 Multfilm video uchun mavzu yuboring:"
        )

    elif text == "🎬 Realistik video":
        context.user_data["mode"] = "realistic"
        await update.message.reply_text(
            "🎬 Realistik video uchun mavzu yuboring:"
        )

    elif text == "🖼 Rasmdan video":
        context.user_data["mode"] = "image"
        await update.message.reply_text(
            "🖼 Video qilish uchun rasm yuboring:"
        )

    elif text == "📁 Videolarim":
        await update.message.reply_text(
            "📁 Hozircha saqlangan videolaringiz yo‘q."
        )

    elif context.user_data.get("mode"):
        mode = context.user_data["mode"]
        context.user_data["mode"] = None

        await update.message.reply_text(
            "✅ So‘rovingiz qabul qilindi!\n\n"
            "Tanlangan tur: " + mode + "\n"
            "AI video yaratish xizmatini hali ulash kerak."
        )

    else:
        await update.message.reply_text(
            "Iltimos, menyudan bo‘limni tanlang.",
            reply_markup=MENU
        )


async def handle_photo(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    if context.user_data.get("mode") != "image":
        await update.message.reply_text(
            "Avval 🖼 Rasmdan video bo‘limini tanlang."
        )
        return

    context.user_data["mode"] = None

    await update.message.reply_text(
        "✅ Rasmingiz qabul qilindi!\n"
        "AI video yaratish xizmatini keyingi bosqichda ulaymiz."
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN topilmadi!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.PHOTO, handle_photo)
    )
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    print("REELSO AI bot ishga tushdi!")
    app.run_polling()


if __name__ == "__main__":
    main()
  
