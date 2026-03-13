from telegram import Update
from telegram.ext import ContextTypes
from config import ADMIN_ID
from kb_admin import admin_main_keys
from kb_user import user_main_keys

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb = admin_main_keys() if update.effective_user.id == ADMIN_ID else user_main_keys()
    await update.message.reply_text("សូមស្វាគមន៏មកកាន់ Saby shop", reply_markup=kb)

async def contact_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    from config import ADMIN_USERNAME
    from telegram import InlineKeyboardButton, InlineKeyboardMarkup
    keyboard = InlineKeyboardMarkup([[InlineKeyboardButton("📱 Telegram", url=f"https://t.me/{ADMIN_USERNAME}")]])
    await update.message.reply_text(f"📞 Contact Admin\n\nTelegram: @{ADMIN_USERNAME}\nPhone: 0972089305", reply_markup=keyboard)

async def error_handler(update, context):
    print(f"Update {update} caused error {context.error}")