import os
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🏆 مشاهده آگهی‌ها", callback_data="ads")],
        [InlineKeyboardButton("➕ ثبت آگهی", callback_data="new")],
        [InlineKeyboardButton("📞 پشتیبانی", callback_data="support")],
        [InlineKeyboardButton("ℹ️ درباره ما", callback_data="about")]
    ]

    await update.message.reply_text(
        "🏰 به بازار کلش آف کلنز خوش آمدید!\n\n"
        "یکی از گزینه‌های زیر را انتخاب کنید:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    messages = {
        "ads": "🏆 بخش آگهی‌ها\n\nفعلاً آگهی‌ای ثبت نشده است.",
        "new": "➕ برای ثبت آگهی، به‌زودی فرم مخصوص فعال می‌شود.",
        "support": "📞 برای ارتباط با پشتیبانی اقدام کنید.",
        "about": "🏰 CoCMarket\nبازار فارسی کلش آف کلنز"
    }

    await query.edit_message_text(messages.get(query.data, "گزینه نامعتبر است."))

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN تنظیم نشده است.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))

    print("CoCMarket Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
