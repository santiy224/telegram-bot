import requests

BOT_TOKEN = "8109520782:AAGItrNRH3UHLIU8ehMhvEMFG4QF2xiOcWI"

last_update_id = None

def send_message(chat_id, text):
    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        data={"chat_id": chat_id, "text": text}
    )

while True:
    res = requests.get(
        f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
    ).json()

    for update in res.get("result", []):
        update_id = update["update_id"]

        if last_update_id is not None and update_id <= last_update_id:
            continue

        last_update_id = update_id

        if "message" in update:
            chat_id = update["message"]["chat"]["id"]

            send_message(chat_id, "Sir abhi offline hai 🤖💳")