from telegram import ReplyKeyboardMarkup

def user_main_keys():
    return ReplyKeyboardMarkup([['View Products', 'Contact Admin']], resize_keyboard=True)

def admin_user_mode_keys():
    return ReplyKeyboardMarkup([['View Products', 'Contact Admin'], ['Switch to Admin']], resize_keyboard=True)