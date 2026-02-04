from datetime import date

LOG_FILE = "log.txt"

def read_log():
    entries = []
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("\t")
                if len(parts) >= 3:
                    d, h, topic = parts[0], parts[1], "\t".join(parts[2:])
                    entries.append((d, float(h), topic))
    except FileNotFoundError:
        pass
    return entries

def write_entry(d, hours, topic):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"{d}\t{hours}\t{topic}\n")

today = date.today().isoformat()
topic = input("Topic studied today: ").strip()

while True:
    try:
        hours = float(input("Hours studied today: "))
        if hours <= 0 or hours > 8:
            print("Please enter a number between 0 and 8.")
            continue
        break
    except ValueError:
        print("Please enter a valid number (example: 2 or 1.5).")

write_entry(today, hours, topic)

entries = read_log()
total = sum(h for _, h, _ in entries)
days = len({d for d, _, _ in entries})
avg = total / days if days else 0

print("\nSaved ✅")
print(f"Total hours so far: {total}")
print(f"Days tracked: {days}")
print(f"Average hours/day: {avg:.2f}")

print("\nLast 3 entries:")
for d, h, t in entries[-3:]:
    print(f"- {d} | {h}h | {t}")
