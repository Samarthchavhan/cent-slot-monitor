import os
import requests
from bs4 import BeautifulSoup

U = 'https://testcisia.it/calendario.php?tolc=cents&l=gb&lingua=inglese'
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
TELEGRAM_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]


def send_telegram(title, body):
    msg = f"{title}\n\n{body}"
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(
        url,
        json={"chat_id": TELEGRAM_CHAT_ID, "text": msg},
        timeout=15,
    )


def check_slots():
    r = requests.get(U, headers={'User-Agent': 'Mozilla/5.0'}, timeout=25)
    s = BeautifulSoup(r.text, 'html.parser')
    found = []

    for x in s.find_all('tr'):
        c = [d.get_text(' ', strip=True) for d in x.find_all('td')]
        if len(c) >= 7 and 'CENT@HOME' in c[0].upper():
            uni = c[1]
            city = c[3]
            seats = c[5].strip()
            state = c[6].upper()
            if seats.isdigit() and int(seats) > 0 and "AVAILABLE" in state:
                found.append(f"{uni} - {city} - {seats} seats")

    if found:
        send_telegram("🚨 CEnT@HOME SLOT AVAILABLE! 🚨", "\n".join(found))
        print("Slot found and alerted!")
    else:
        print("No slots available right now.")


if __name__ == "__main__":
    check_slots()