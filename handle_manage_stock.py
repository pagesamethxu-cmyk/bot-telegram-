from database import get_db_connection
from utils_helper import esc
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from config import ADMIN_ID

async def admin_view_products(update, context):
    if update.effective_user.id != ADMIN_ID: return
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT category, COUNT(*), SUM(CASE WHEN sold=0 THEN 1 ELSE 0 END), SUM(CASE WHEN sold=1 THEN 1 ELSE 0 END), MIN(price) FROM accounts GROUP BY category")
    rows = cursor.fetchall()
    conn.close()
    if not rows:
        await update.message.reply_text("មិនមានទំនិញក្នុង stock ទេ។")
        return
    msg = "*របាយការណ៍ Stock ទាំងអស់*\n\n"
    for row in rows:
        msg += f"ប្រភេទ: *{esc(row[0])}*\nតម្លៃ: {esc(f'${row[4]}')}\nសរុប: {row[1]}  នៅសល់: {row[2]}  លក់ហើយ: {row[3]}\n\\-\\-\\-\\-\\-\\-\\-\\-\\-\\-\n"
    keyboard = [[InlineKeyboardButton(row[0], callback_data=f"editcat_{row[0]}")] for row in rows]
    keyboard.append([InlineKeyboardButton("បិទ", callback_data="close_menu")])
    await update.message.reply_text(msg, parse_mode='MarkdownV2', reply_markup=InlineKeyboardMarkup(keyboard))