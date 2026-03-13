import asyncio
import concurrent.futures
from payment_logic import http_check_payment, is_paid
from database import get_db_connection
from utils_helper import esc
from config import ADMIN_ID

executor = concurrent.futures.ThreadPoolExecutor(max_workers=10)

async def auto_check_payment(context, chat_id, md5, cat, qty, total_price, user_name, user_username):
    loop = asyncio.get_running_loop()
    for i in range(45):
        await asyncio.sleep(8)
        try:
            result = await loop.run_in_executor(executor, http_check_payment, md5)
            if is_paid(result):
                conn = get_db_connection()
                cursor = conn.cursor()
                cursor.execute("SELECT id, email, password FROM accounts WHERE category=? AND sold=0 LIMIT ?", (cat, qty))
                items = cursor.fetchall()
                if len(items) >= qty:
                    acc_details = f"*បង់ប្រាក់ជោគជ័យ\\!*\n\nទិន្នន័យ *{esc(cat)}* របស់អ្នក:\n"
                    for item in items:
                        acc_details += f"Email: `{esc(item['email'])}`\nPass: `{esc(item['password'])}`\n\\-\\-\\-\n"
                        cursor.execute("UPDATE accounts SET sold=1 WHERE id=?", (item['id'],))
                    conn.commit()
                    await context.bot.send_message(chat_id=chat_id, text=acc_details, parse_mode='MarkdownV2')
                conn.close()
                return
        except: pass