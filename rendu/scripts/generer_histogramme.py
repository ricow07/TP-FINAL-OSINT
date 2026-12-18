import csv, re
from collections import Counter
from pathlib import Path

csv_path = Path("rendu/chronologie.csv")
heures = []

with csv_path.open(encoding="utf-8", errors="ignore") as f:
    for row in csv.reader(f):
        ligne = " ".join(row)
        for h in re.findall(r'\b([01]\d|2[0-3])[:h][0-5]\d\b', ligne):
            heures.append(int(h))

counts = Counter(heures)
xs = list(range(24))
ys = [counts.get(h, 0) for h in xs]

try:
    import matplotlib.pyplot as plt
    plt.figure(figsize=(10, 4.5))
    plt.bar(xs, ys, color="#2b5c8f", edgecolor="white")
    plt.xticks(xs, [f"{h:02d}h" for h in xs], rotation=45)
    plt.xlabel("Heure de la journée")
    plt.ylabel("Nombre d'événements")
    plt.title("Histogramme des heures d'activité (chronologie Valmeris)")
    plt.tight_layout()
    plt.savefig("rendu/histogramme-heures.png", dpi=150)
    print("OK : rendu/histogramme-heures.png créé.")
except ImportError:
    print("matplotlib non installé. Lance : py -m pip install matplotlib")
