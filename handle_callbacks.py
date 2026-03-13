from payment_logic import http_check_payment, is_paid
from database import get_db_connection
import asyncio
import concurrent.futures

executor = concurrent.futures.ThreadPoolExecutor(max_workers=10)

async def check_payment_done(update, context):
    query = update.callback_query
    await query.answer("កំពុងពិនិត្យ...")
    md5 = context.user_data.get('md5')
    if not md5: return
    loop = asyncio.get_running_loop()
    result = await loop.run_in_executor(executor, http_check_payment, md5)
    if is_paid(result):
        await query.message.reply_text("ទទួលបានការផ្ទេរប្រាក់! សូមរង់ចាំ Bot បញ្ជូនទិន្នន័យ។")
    else:
        await query.message.reply_text("មិនទាន់ឃើញមានលុយចូលទេ។")