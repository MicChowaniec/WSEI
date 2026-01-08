import threading
import requests

API_URL = "http://universities.hipolabs.com/search"
countries = [
    "Poland", "Germany", "France", "Italy", "Spain",
    "Portugal", "Netherlands", "Belgium", "Austria", "Sweden",
    "Norway", "Finland", "Denmark", "Czech Republic", "Slovakia",
    "Hungary", "Romania", "Bulgaria", "Greece", "Ireland"
]

results = {}
lock = threading.Lock()


def fetch_universities(country: str):
    try:
        response = requests.get(API_URL, params={"country": country}, timeout=10)
        response.raise_for_status()
        data = response.json()

        university_names = [uni["name"] for uni in data]

        with lock:
            results[country] = university_names

    except requests.RequestException as e:
        with lock:
            results[country] = []
        print(f"Error fetching data for {country}: {e}")


threads = []

for country in countries:
    thread = threading.Thread(target=fetch_universities, args=(country,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print(results)
