import re 
from bakong_khqr import KHQR
BOT_TOKEN ="Your token"
ADMIN_ID ="Your ID"
ADMIN_USERNAME ="korbsameth"
BAKONG_CHECK_URL="https://bakong.apsara.fun/v1/check_transaction_by_md5"

#config bakong api

BAKONG_CONFIG ={
    "jwt_token": "Your API bakong",
    "bank_account": "sameth_korb2@aclb",
    "merchant_name": "Saby Shop",
    "merchant_city": "Phnom Penh",
    "store_label": "Sameth Store",
    "phone_number": "0972089305",
    "terminal_label": "webqr",  
}

khqr_claient = KHQR(BAKONG_CONFIG["jwt_token"])
