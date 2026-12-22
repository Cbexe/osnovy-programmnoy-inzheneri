from collections import Counter, defaultdict


def totals(workouts):
    return {
        "count": len(workouts),
        "calories": sum(w["calories"] for w in workouts),
        "minutes": sum(w["duration"] for w in workouts),
        "distance": sum(w["distance"] for w in workouts),
    }


def show_totals(stats):
    print("Сожжено калорий:", stats["calories"])
    print(f"Общее время: {stats['minutes'] / 60:.1f} ч")
    print(f"Пройдено дистанции: {stats['distance']:.1f} км")


def get_stats(users, workouts):
    stats = totals(workouts)
    stats["users"] = len(users)
    print("ОБЩАЯ СТАТИСТИКА")
    print("Всего тренировок:", stats["count"])
    print("Всего пользователей:", stats["users"])
    show_totals(stats)
    return stats


def analyze_user_activity(users):
    activity = []
    for user in users:
        row = totals(user["workouts"])
        row["name"] = user["name"]
        row["level"] = user["fitness_level"]
        activity.append(row)
    activity.sort(key=lambda row: row["count"], reverse=True)
    print("\nТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ")
    for i, row in enumerate(activity[:3], 1):
        print(f"{i}. {row['name']} ({row['level']})")
        print(f"   Тренировок: {row['count']}, калорий: {row['calories']}, "
              f"время: {row['minutes'] / 60:.1f} ч")
    return activity


def analyze_workout_types(workouts):
    groups = defaultdict(list)
    for workout in workouts:
        groups[workout["type"]].append(workout)

    print("\nРАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК")
    result = {}
    for name, group in groups.items():
        row = totals(group)
        count = len(group)
        row["percent"] = count / len(workouts) * 100
        row["rate"] = row["calories"] / row["minutes"]
        print(f"{name.capitalize()}: {count} ({row['percent']:.1f}%)")
        print(f"  Средняя длительность: {row['minutes'] / count:.0f} мин")
        print(f"  Средние калории: {row['calories'] / count:.0f} ккал")
        result[name] = row
    return result


def find_user(users, user_name):
    name = user_name.strip().casefold()
    return next((u for u in users if u["name"].casefold() == name), None)


def find_user_workouts(users, user_name):
    user = find_user(users, user_name)
    return user["workouts"] if user else []


def analyze_user(user, workouts):
    stats = totals(workouts)
    print("\nДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ:", user["name"])
    print(f"Возраст: {user['age']} лет, вес: {user['weight']:g} кг")
    print("Уровень:", user["fitness_level"])
    print("Тренировок:", len(workouts))
    show_totals(stats)
    if workouts:
        types = Counter(w["type"] for w in workouts)
        print(f"Средние калории за тренировку: {stats['calories'] / len(workouts):.0f}")
        print("Любимый тип тренировки:", types.most_common(1)[0][0])
    return stats
