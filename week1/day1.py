# Day 1 — Python basics (Samir)

# 1) Print + variables
name = "Samir"
goal_salary = 1500
print("Name:", name)
print("Goal salary:", goal_salary)

print("-" * 30)

# 2) Input + type conversion
hours_per_day = int(input("How many hours per day will you study? "))
weeks = 12
days_per_week = 6
total_hours = hours_per_day * days_per_week * weeks
print(f"If you study {hours_per_day} hours/day, in {weeks} weeks you will study {total_hours} hours.")

print("-" * 30)

# 3) List + loop
roles = ["QA Automation", "Backend (FastAPI)", "Data Automation"]
for i, role in enumerate(roles, start=1):
    print(f"{i}. {role}")

print("-" * 30)

# 4) Dict + simple logic
profile = {"english": "good", "hours_per_day": 2, "remote_goal": True}

if profile["english"] == "good" and profile["hours_per_day"] >= 2:
    print("Strong remote candidate path")
else:
    print("We can still do it, but we need more time or more hours/day.")

print("-" * 30)

# 5) Function
def weekly_hours(hours_per_day, days=6):
    return hours_per_day * days

print("Weekly study hours (2h/day):", weekly_hours(2))
