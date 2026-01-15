import requests
import time
import re
from datetime import datetime

BASE_URL = "https://arb0.com/api/daily_gift"
UID = "2109115442"

HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0"
}

def log(msg):
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}", flush=True)

def request_gift():
    try:
        r = requests.post(BASE_URL, json={"telegram_uid": UID}, headers=HEADERS, timeout=15)
        return r.json()
    except Exception as e:
        log(f"ERROR: {e}")
        return None

def extract_wait_time(message):
    h = m = 0
    h_match = re.search(r'(\d+)\s*ساعة', message)
    m_match = re.search(r'(\d+)\s*دقيقة', message)
    if h_match:
        h = int(h_match.group(1))
    if m_match:
        m = int(m_match.group(1))
    return h * 3600 + m * 60

log("Daily Gift Bot Started...")

while True:
    result = request_gift()

    if not result:
        log("Retry after 60 seconds بسبب خطأ اتصال")
        time.sleep(60)
        continue

    if result.get("ok"):
        reward = result.get("reward", 0)
        log(f"SUCCESS: Got {reward} IQD 🎁")
        # بعد النجاح ننتظر 8 ساعات (احتياطياً)
        time.sleep(8 * 3600)
    else:
        msg = result.get("message", "")
        log(f"WAIT: {msg}")
        wait_seconds = extract_wait_time(msg)

        if wait_seconds <= 0:
            log("Unknown wait time, retry after 5 minutes")
            time.sleep(300)
        else:
            log(f"Sleeping for {wait_seconds} seconds دقيقة بدقة...")
            time.sleep(wait_seconds + 2)