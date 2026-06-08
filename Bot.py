import requests
import time
import random

TOKEN = "PASTE_YOUR_NEW_TOKEN"
CHAT_ID = "157828443"

pairs = ["GBPJPY","EURJPY","AUDJPY","CADJPY","EURUSD","GBPUSD","AUDNZD","CHFJPY","XAUUSD"]

def send(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

send("🚨 Mr Chazon Bot is LIVE ✅")

while True:
    pair = random.choice(pairs)

    message = f"""🚨 Mr Chazon Alert

PAIR: {pair}
TYPE: BUY  
TIMEFRAME: M15  

ENTRY: zone  
SL: below sweep  
TP: 1:2 RR  

SETUP: Sweep + BOS + FVG  
HTF: H1 + H4 aligned
"""

    send(message)

    time.sleep(1800)  # every 30 mins
