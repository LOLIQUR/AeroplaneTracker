from src.aeroplane import Aeroplane
from src.aeroplanes_api import AeroplanesAPI
from src.json_saver import JSONSaver


def user_interaction():
    """Функция для взаимодействия с пользователем через консоль."""
    api = AeroplanesAPI()
    saver = JSONSaver()

    while True:
        print("\n=== Меню ===")
        print("1. Получить информацию о самолётах по стране")
        print("2. Показать топ N самолётов по высоте")
        print("3. Показать самолёты по стране регистрации")
        print("4. Очистить сохранённые данные")
        print("5. Выйти")

        choice = input("Выберите действие (1-5): ")

        if choice == "1":
            country = input("Введите название страны: ")
            try:
                bounds = api.get_country_bounds(country)
                aeroplanes_data = api.get_aeroplanes_in_bounds(bounds)
                if not aeroplanes_data:
                    print(f"В воздушном пространстве '{country}' самолётов не найдено.")
                else:
                    aeroplanes = []
                    for data in aeroplanes_data:
                        try:
                            aeroplane = Aeroplane(
                                icao24=data["icao24"],
                                callsign=data["callsign"],
                                origin_country=data["origin_country"],
                                longitude=data["longitude"],
                                latitude=data["latitude"],
                                altitude=data["altitude"],
                                velocity=data["velocity"],
                            )
                            aeroplanes.append(aeroplane)
                            saver.add_aeroplane(aeroplane)
                        except ValueError as e:
                            print(f"Ошибка при создании самолёта: {e}")
                    print(f"Найдено и сохранено {len(aeroplanes)} самолётов.")
            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "2":
            try:
                top_n = int(input("Введите количество самолётов для топа: "))
                all_aeroplanes = []
                # Загружаем все сохранённые самолёты (простейший способ — читать файл)
                import json

                with open("data/aeroplanes.json", "r", encoding="utf-8") as f:
                    data = json.load(f)
                for item in data:
                    all_aeroplanes.append(Aeroplane(**item))
                top = sorted(all_aeroplanes, key=lambda x: x.altitude, reverse=True)[:top_n]
                print(f"\nТоп {top_n} самолётов по высоте:")
                for i, a in enumerate(top, 1):
                    print(f"{i}. {a.callsign} ({a.origin_country}) — высота: {a.altitude} м")
            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "3":
            country = input("Введите страну регистрации: ")
            filtered = saver.get_aeroplanes_by_country(country)
            print(f"\nСамолёты с регистрацией в '{country}':")
            for a in filtered:
                print(f"  - {a.callsign} (ICAO: {a.icao24})")

        elif choice == "4":
            saver.clear_all()
            print("Все данные очищены.")

        elif choice == "5":
            print("Выход из программы.")
            break

        else:
            print("Неверный выбор. Попробуйте снова.")
