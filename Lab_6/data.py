from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent


def load_users_data(path=ROOT / "users.xml"):
    users = []
    for node in ET.parse(path).findall("user"):
        user = {field.tag: field.text.strip() for field in node}
        user["user_id"] = int(user["user_id"])
        user["age"] = int(user["age"])
        user["weight"] = float(user["weight"])
        user["workouts"] = []
        users.append(user)
    return users


def load_workouts_data(path=ROOT / "workouts.xml"):
    workouts = []
    for node in ET.parse(path).findall("workout"):
        workout = {field.tag: field.text.strip() for field in node}
        for key in ("workout_id", "user_id", "duration", "calories", "avg_heart_rate"):
            workout[key] = int(workout[key])
        workout["distance"] = float(workout["distance"])
        if workout["duration"] <= 0:
            raise ValueError("Длительность должна быть положительной")
        workouts.append(workout)
    return workouts


def link_workouts(users, workouts):
    by_id = {user["user_id"]: user for user in users}
    for user in users:
        user["workouts"] = []
    for workout in workouts:
        by_id[workout["user_id"]]["workouts"].append(workout)
