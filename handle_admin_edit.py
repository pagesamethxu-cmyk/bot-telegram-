from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from database import get_db_connection
from utils_helper import esc
from states_list import EDIT_PRICE, EDIT_PHOTO
from telegram.ext import ConversationHandler
from kb_admin import admin_main_keys

async def do_edit_price(update, context):
    try:
        new_price = float(update.message.text.strip())
        cat = context.user_data.get('edit_cat')
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE accounts SET price=? WHERE category=?", (new_price, cat))
        conn.commit()
        conn.close()
        await update.message.reply_text(f"បានកែតម្លៃ {cat} ទៅ ${new_price} រួចរាល់!", reply_markup=admin_main_keys())
        return ConversationHandler.END
    except: return EDIT_PRICE

async def do_edit_photo(update, context):
    if not update.message.photo: return EDIT_PHOTO
    cat = context.user_data.get('edit_cat')
    new_photo_id = update.message.photo[-1].file_id
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE accounts SET photo_id=? WHERE category=?", (new_photo_id, cat))
    conn.commit()
    conn.close()
    await update.message.reply_text(f"បានកែរូបភាព {cat} រួចរាល់!", reply_markup=admin_main_keys())
    return ConversationHandler.END