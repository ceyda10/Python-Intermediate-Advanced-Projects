import requests 
import json
import time
import os
base_dir = os.path.dirname(os.path.abspath(__file__))
config_path = os.path.join(base_dir, "config.json")
history_path = os.path.join(base_dir, "history.json")
from datetime import datetime
with open(config_path, "r", encoding="utf-8") as f:
    config = json.load(f)
url = "https://api.coingecko.com/api/v3/simple/price"
params = {
    "ids": ",".join(config["crypto"].keys()),
    "vs_currencies":"try"
    }
try:
    while True:
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.RequestException as err:
            print(f"Connection error: {err}")
            time.sleep(60)
            continue
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        for coin, info in config["crypto"].items():
            current_price = data[coin][info["currency"]]
            target_price = info["target_price"]
            if current_price >= target_price:
                print(f" ALERT: {coin.upper()} reached target! Current: {current_price} {info["currency"].upper()} (Target: {target_price})")
            else:
                print(f" {coin.upper()}: {current_price} {info["currency"].upper()} (Target: {target_price})")
        record = {
            "timestamp": timestamp,
            "prices": data
        }
        try:
            with open(history_path, "r", encoding="utf-8") as f:
                history = json.load(f)
        except FileNotFoundError:
            history = []
        history.append(record)
        with open("history.json", "w", encoding="utf-8") as f:
            json.dump(history, f, indent=4, ensure_ascii=False)
        time.sleep(60)
except KeyboardInterrupt:
    print("\nTracker stopped.")
        
    
    
    
        