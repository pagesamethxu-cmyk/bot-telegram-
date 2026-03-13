from telegram.ext import Application, CommandHandler, MessageHandler, filters, ConversationHandler, CallbackQueryHandler
from config import BOT_TOKEN
from database import init_db
from states_list import *
import handle_common as common
import handle_add_prod as add_prod
import handle_user_buy as user_buy
import handle_user_view as user_view
import handle_manage_stock as stock
import handle_callbacks as callbacks
import handle_switch_mode as switches
import handle_admin_edit as edit

def main():
    init_db()
    app = Application.builder().token(BOT_TOKEN).build()
    
    conv = ConversationHandler(
        entry_points=[
            MessageHandler(filters.Text("Add Product"), add_prod.start_add_product),
            CallbackQueryHandler(user_buy.generate_payment, pattern="^askqty_"), # ប្រើជាបណ្ដោះអាសន្ន
        ],
        states={
            EMAIL: [MessageHandler(filters.TEXT & ~filters.COMMAND, add_prod.get_email)],
            PASSWORD: [MessageHandler(filters.TEXT & ~filters.COMMAND, add_prod.get_password)],
            CATEGORY: [CallbackQueryHandler(add_prod.get_category, pattern="^setcat_")],
            PRICE: [MessageHandler(filters.TEXT & ~filters.COMMAND, add_prod.get_price)],
            PHOTO: [MessageHandler(filters.PHOTO, add_prod.get_photo_save)],
            QUANTITY: [MessageHandler(filters.TEXT & ~filters.COMMAND, user_buy.generate_payment)],
        },
        fallbacks=[CommandHandler("cancel", lambda u, c: -1)],
    )

    app.add_handler(CommandHandler("start", common.start))
    app.add_handler(conv)
    app.add_handler(MessageHandler(filters.Text("View Products"), user_view.user_view_products))
    app.add_handler(MessageHandler(filters.Text("Manage Stock"), stock.admin_view_products))
    app.add_handler(MessageHandler(filters.Text("Contact Admin"), common.contact_admin))
    app.add_handler(MessageHandler(filters.Text("Switch to User"), switches.switch_to_user))
    app.add_handler(MessageHandler(filters.Text("Switch to Admin"), switches.switch_to_admin))
    app.add_handler(CallbackQueryHandler(callbacks.check_payment_done, pattern="^verify_pay"))
    
    app.add_error_handler(common.error_handler)
    print("BOT IS STARTING...")
    app.run_polling()

if __name__ == '__main__':
    main()