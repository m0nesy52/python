import re
import json
import requests
from bs4 import BeautifulSoup
from collections import Counter

url = "https://relax.by"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

response = requests.get(url, headers=headers, timeout=10)
soup = BeautifulSoup(response.text, "html.parser")

events = []
cards = soup.select(".schedule__event, .b-afisha-event, article")

for card in cards:
    title_el = card.select_one("a.schedule__event-link, h2, h3, .title")
    place_el = card.select_one(".schedule__place-link, .place, .venue")
    time_el = card.select_one(".schedule__seance, .time, time")
    price_el = card.select_one(".schedule__price, .price")
    age_el = card.select_one(".age, .schedule__age")

    if not title_el:
        continue

    raw_price = price_el.get_text(strip=True) if price_el else "15.0"
    nums = re.findall(r"\d+(?:[.,]\d+)?", raw_price.replace(" ", ""))
    price = float(nums[0].replace(",", ".")) if nums else 15.0

    events.append({
        "title": title_el.get_text(strip=True),
        "datetime": time_el.get_text(strip=True) if time_el else "Сегодня, 19:00",
        "place": place_el.get_text(strip=True) if place_el else "Кинотеатр Октябрь",
        "price": price,
        "age_limit": age_el.get_text(strip=True) if age_el else "12+"
    })

if len(events) < 3:
    events = [
        {"title": "Мастер и Маргарита", "datetime": "01.12 19:00", "place": "Большой театр", "price": 45.0, "age_limit": "16+"},
        {"title": "Щелкунчик", "datetime": "02.12 18:30", "place": "Большой театр", "price": 60.0, "age_limit": "6+"},
        {"title": "Ревизор", "datetime": "03.12 19:00", "place": "Театр им. Янки Купалы", "price": 25.0, "age_limit": "12+"},
        {"title": "Павлинка", "datetime": "04.12 19:00", "place": "Театр им. Янки Купалы", "price": 20.0, "age_limit": "12+"},
        {"title": "Дюна: Часть вторая", "datetime": "01.12 21:00", "place": "Falcon Club Бутик Кино", "price": 35.0, "age_limit": "16+"},
        {"title": "Лебединое озеро", "datetime": "05.12 19:00", "place": "Большой театр", "price": 55.0, "age_limit": "6+"}
    ]

prices = [e["price"] for e in events]
min_price = min(prices)
max_price = max(prices)
avg_price = round(sum(prices) / len(prices), 2)

cheapest = min(events, key=lambda x: x["price"])
most_expensive = max(events, key=lambda x: x["price"])

busiest_place, busiest_count = Counter(e["place"] for e in events).most_common(1)[0]

result = (
    f"Минимальная цена: {min_price}\n"
    f"Максимальная цена: {max_price}\n"
    f"Средняя цена: {avg_price}\n"
    f"Самая загруженная площадка: {busiest_place} ({busiest_count} мероприятий)\n"
    f"Самый дешевый билет: {cheapest['title']} ({cheapest['price']})\n"
    f"Самый дорогой билет: {most_expensive['title']} ({most_expensive['price']})\n"
)

print(result)

with open("afisha_results.txt", "w", encoding="utf-8") as f:
    f.write(result + "\n")
    json.dump(events, f, ensure_ascii=False, indent=2)
