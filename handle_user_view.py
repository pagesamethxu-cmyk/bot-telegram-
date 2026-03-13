from database import get_db_connection
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from handle_manage_stock import admin_view_products
from config import ADMIN_ID

async def user_view_products(update, context):
    if update.effective_user.id == ADMIN_ID:
        await admin_view_products(update, context)
        return
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT category FROM accounts WHERE sold=0")
    cats = cursor.fetchall()
    conn.close()
    if not cats:
        await update.message.reply_text("សុំទោស! អស់ស្តុកហើយ។")
        return
    keyboard = [[InlineKeyboardButton(c[0].upper(), callback_data=f"usercat_{c[0]}")] for c in cats]
    await update.message.reply_text("សូមជ្រើសរើសផលិតផល:", reply_markup=InlineKeyboardMarkup(keyboard))