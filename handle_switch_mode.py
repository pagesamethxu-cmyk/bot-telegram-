from config import ADMIN_ID
from kb_user import admin_user_mode_keys
from kb_admin import admin_main_keys

async def switch_to_user(update, context):
    if update.effective_user.id == ADMIN_ID:
        await update.message.reply_text("បានប្តូរទៅ User Mode", reply_markup=admin_user_mode_keys())

async def switch_to_admin(update, context):
    if update.effective_user.id == ADMIN_ID:
        await update.message.reply_text("បានប្តូរទៅ Admin Mode", reply_markup=admin_main_keys())