import requests
from config import BAKONG_CONFIG, BAKONG_CHECK_URL

def http_check_payment(md5):
    try:
        headers = {
            "Authorization": f"Bearer {BAKONG_CONFIG['jwt_token']}",
            "Content-Type": "application/json"
        }
        response = requests.post(BAKONG_CHECK_URL, json={"md5": md5}, headers=headers, timeout=15, verify=False)
        return response.json()
    except Exception as e:
        print(f"[HTTP] error: {e}")
        return None

def is_paid(result):
    if result is None: return False
    if isinstance(result, str): return result.strip().upper() == "PAID"
    if isinstance(result, dict):
        if result.get('status', '').upper() == 'SUCCESS': return True
        if result.get('responseCode') == 0:
            data = result.get('data') or {}
            if isinstance(data, dict) and data.get('status', '').upper() == 'SUCCESS': return True
    return False