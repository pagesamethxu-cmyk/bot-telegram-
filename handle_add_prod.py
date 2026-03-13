from telegram import Update, ReplyKeyboardRemove
from telegram.ext import ContextTypes, ConversationHandler
from states_list import EMAIL, PASSWORD, CATEGORY, PRICE, PHOTO
from kb_admin import category_keys, admin_main_keys
from database import get_db_connection

async def start_add_product(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ជំហានទី ១: ផ្ញើ Email", reply_markup=ReplyKeyboardRemove())
    return EMAIL

async def get_email(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['email'] = update.message.text
    await update.message.reply_text("ជំហានទី ២: ផ្ញើ Password")
    return PASSWORD

async def get_password(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['password'] = update.message.text
    await update.message.reply_text("ជំហានទី ៣: ជ្រើសរើសប្រភេទ", reply_markup=category_keys())
    return CATEGORY

async def get_category(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    cat = query.data.replace("setcat_", "")
    context.user_data['category'] = cat
    await query.edit_message_text(f"បានជ្រើសរើស: {cat}\nជំហានទី ៤: បញ្ចូលតម្លៃ ($):")
    return PRICE

async def get_price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        context.user_data['price'] = float(update.message.text)
        await update.message.reply_text("ជំហានទី ៥: ផ្ញើរូបភាព")
        return PHOTO
    except: return PRICE

async def get_photo_save(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.photo: return PHOTO
    f_id = update.message.photo[-1].file_id
    ud = context.user_data
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO accounts (category, price, email, password, photo_id) VALUES (?,?,?,?,?)", (ud['category'], ud['price'], ud['email'], ud['password'], f_id))
    conn.commit()
    conn.close()
    await update.message.reply_text("បញ្ចូលទំនិញរួចរាល់!", reply_markup=admin_main_keys())
    return ConversationHandler.END