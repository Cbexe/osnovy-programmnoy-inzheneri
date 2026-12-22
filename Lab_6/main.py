import sys
from xml.etree.ElementTree import ParseError

from data import load_users_data, load_workouts_data, link_workouts
from analysis import (get_stats, analyze_user_activity, analyze_workout_types,
                      find_user, find_user_workouts, analyze_user)
from charts import save_charts


def main():
    users = load_users_data()
    workouts = load_workouts_data()
    link_workouts(users, workouts)
    get_stats(users, workouts)
    activity = analyze_user_activity(users)
    types = analyze_workout_types(workouts)
    print("\nДиаграммы:", save_charts(activity, types))
    name = sys.argv[1] if len(sys.argv) > 1 else input("Введите имя пользователя: ")
    user = find_user(users, name)
    if user:
        analyze_user(user, find_user_workouts(users, name))
    else:
        print("Пользователь не найден")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ParseError, ValueError, KeyError) as error:
        sys.exit(f"Ошибка обработки данных: {error}")
