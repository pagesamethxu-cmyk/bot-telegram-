from telegram import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup

def admin_main_keys():
    return ReplyKeyboardMarkup([['Add Product', 'Manage Stock'], ['View Products', 'Contact Admin'], ['Switch to User']], resize_keyboard=True)

def category_keys():
    keyboard = [
        [InlineKeyboardButton("YouTube", callback_data="setcat_YouTube"), InlineKeyboardButton("CapCut", callback_data="setcat_CapCut")],
        [InlineKeyboardButton("Canva", callback_data="setcat_Canva"), InlineKeyboardButton("Spotify", callback_data="setcat_Spotify")]
    ]
    return InlineKeyboardMarkup(keyboard)