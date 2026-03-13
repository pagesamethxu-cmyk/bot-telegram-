import qrcode, io, time
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from config import khqr_client, BAKONG_CONFIG
from database import get_db_connection
from states_list import QUANTITY
from service_checker import auto_check_payment

async def generate_payment(update, context):
    user_text = update.message.text.strip()
    if not user_text.isdigit(): return QUANTITY
    qty = int(user_text)
    cat = context.user_data.get('buy_cat')
    price = context.user_data.get('unit_price')
    
    total = round(qty * float(price), 2)
    bill_no = f"INV-{int(time.time())}"
    qr_res = khqr_client.create_qr(BAKONG_CONFIG["bank_account"], BAKONG_CONFIG["merchant_name"], BAKONG_CONFIG["merchant_city"], total, "USD", BAKONG_CONFIG["store_label"], BAKONG_CONFIG["phone_number"], bill_no, BAKONG_CONFIG["terminal_label"])
    qr_data = str(qr_res)
    md5_val = khqr_client.generate_md5(qr_data)
    context.user_data['md5'] = md5_val
    
    qr_img = qrcode.make(qr_data)
    bio = io.BytesIO(); bio.name = 'payment_qr.png'
    qr_img.save(bio, 'PNG'); bio.seek(0)
    
    confirm_btn = InlineKeyboardMarkup([[InlineKeyboardButton("ឆែកការទូទាត់", callback_data="verify_pay")]])
    await context.bot.send_photo(chat_id=update.effective_chat.id, photo=bio, caption=f"ទំនិញ: {cat}\nចំនួន: {qty}\nសរុប: ${total:.2f} USD\n\nសូមស្កែន QR Code ដើម្បីបង់ប្រាក់", reply_markup=confirm_btn)
    
    context.application.create_task(auto_check_payment(context, update.effective_chat.id, md5_val, cat, qty, total, update.effective_user.first_name, update.effective_user.username))
    return -1 # ConversationHandler.END