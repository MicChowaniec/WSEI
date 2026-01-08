import requests
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

URL = "https://danepubliczne.imgw.pl/api/data/meteo/format/xml"

fig, ax = plt.subplots(figsize=(10, 5))


def fetch_wind_data():
    response = requests.get(URL, timeout=5)
    response.raise_for_status()

    root = ET.fromstring(response.content)

    speeds = []

    for station in root.findall("item"):
        speed_text = station.findtext("wiatr_srednia_predkosc")

        if not speed_text:
            continue

        try:
            speeds.append(float(speed_text))
        except ValueError:
            pass

    return speeds


def update(frame):
    ax.clear()

    speeds = fetch_wind_data()

    if not speeds:
        ax.set_title("Brak danych o prędkości wiatru")
        return

    avg = sum(speeds) / len(speeds)

    ax.bar(range(len(speeds)), speeds)
    ax.axhline(
        y=avg,
        linestyle="--",
        label=f"Średnia = {avg:.2f} m/s"
    )

    ax.set_xlabel("Kolejne stacje")
    ax.set_ylabel("Średnia prędkość wiatru [m/s]")
    ax.set_title("Prędkość wiatru – stacje IMGW (odświeżanie co 10 s)")
    ax.legend()


ani = FuncAnimation(
    fig,
    update,
    interval=10000,
    cache_frame_data=False
)

plt.tight_layout()
plt.show()
