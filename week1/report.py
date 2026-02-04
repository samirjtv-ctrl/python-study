from collections import Counter, defaultdict
from datetime import datetime, timedelta

LOG_FILE = "log.txt"

def read_entries():
    entries = []
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split("\t")
            if len(parts) >= 3:
                d = parts[0]
                hours = float(parts[1])
                topic = "\t".join(parts[2:])
                entries.append((d, hours, topic))
    return entries

entries = read_entries()

total = sum(h for _, h, _ in entries)
print("TOTAL HOURS:", total)

# Hours per day
hours_by_day = defaultdict(float)
for d, h, _ in entries:
    hours_by_day[d] += h

print("\nHOURS BY DAY:")
for d, h in sorted(hours_by_day.items()):
    print(f"- {d}: {h}h")

# Most common topics (normalize)
topics = [t.strip().lower().replace("phython", "python") for _, _, t in entries]
top = Counter(topics).most_common(5)

print("\nTOP TOPICS:")
for topic, count in top:
    print(f"- {topic} ({count})")

# Streak (consecutive days)
days = sorted({datetime.strptime(d, "%Y-%m-%d").date() for d, _, _ in entries})
streak = 0
best = 0
prev = None
for day in days:
    if prev is None or day == prev + timedelta(days=1):
        streak += 1
    else:
        streak = 1
    best = max(best, streak)
    prev = day

print("\nSTREAK:")
print("Current streak (based on logged days):", streak)
print("Best streak:", best)
