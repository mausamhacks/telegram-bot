from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler
import os

TOKEN = os.getenv("TOKEN")

async def start(update: Update, context):
    keyboard = [
        [InlineKeyboardButton("Instagram", callback_data="Instagram"),
         InlineKeyboardButton("Github", callback_data="Github")],
        [InlineKeyboardButton("Facebook", callback_data="Facebook"),
         InlineKeyboardButton("Gmail", callback_data="Gmail")]
    ]

    await update.message.reply_text(
        "⚡ Select the option below",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button_click(update: Update, context):
    query = update.callback_query
    await query.answer()
    await query.message.reply_text(f"✅ You selected: {query.data}")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_click))
app.run_polling()
