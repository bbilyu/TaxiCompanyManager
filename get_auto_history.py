import psycopg2
import pandas as pd
import re
import os
from sqlalchemy import create_engine
import json
from dotenv import load_dotenv
def clean_filename(name):
    """Удаляет недопустимые символы из имени файла"""
    return re.sub(r'[^\wА-Яа-яёЁ -]', '', name).replace(' ', '_')


def load_db_settings():
    """Загружает настройки БД из .env файла"""
    # Загружаем переменные из файла .env
    env_file = 'get_auto_history_settings_env'
    if not os.path.exists(env_file):
        raise FileNotFoundError(f"Файл настроек {env_file} не найден!")

    load_dotenv(env_file)

    # Получаем параметры подключения
    db_params = {
        'host': os.getenv('DB_HOST'),
        'port': os.getenv('DB_PORT'),
        'database': os.getenv('DB_NAME'),
        'user': os.getenv('DB_USER'),
        'password': os.getenv('DB_PASSWORD')
    }

    # Проверяем, что все параметры заданы
    for key, value in db_params.items():
        if value is None:
            raise ValueError(f"Не задан параметр {key} в файле {env_file}")

    return db_params


def main():
    try:
        # Загружаем настройки из .env файла
        db_params = load_db_settings()

        # Подключение к базе данных
        conn = psycopg2.connect(**db_params)
        cursor = conn.cursor()

        # Получаем список машин
        cursor.execute("SELECT car_id, brand, model, state_number FROM public.\"Cars\" ORDER BY car_id")
        cars = cursor.fetchall()

        if not cars:
            print("В базе нет машин!")
            return

        # Выводим список машин
        print("\nСписок доступных машин:")
        for idx, car in enumerate(cars, 1):
            print(f"{idx}. {car[1]} {car[2]} [Госномер: {car[3]}]")

        # Выбор машины
        try:
            choice = int(input("\nВыберите номер машины: "))
        except ValueError:
            print("Ошибка: введите число!")
            return

        if choice < 1 or choice > len(cars):
            print("Неверный выбор!")
            return

        car_id = cars[choice - 1][0]
        car_info = f"{cars[choice - 1][1]} {cars[choice - 1][2]}"
        safe_filename = clean_filename(car_info) + "_report.xlsx"

        # Создаем подключение для pandas
        engine = create_engine(
            f'postgresql+psycopg2://{db_params["user"]}:{db_params["password"]}@'
            f'{db_params["host"]}:{db_params["port"]}/{db_params["database"]}'
        )

        # Проверяем доступность директории для записи
        if not os.access('.', os.W_OK):
            print("Ошибка: нет прав на запись в текущую директорию!")
            return

        print(f"\nСоздаем файл: {safe_filename}")

        # Собираем данные из связанных таблиц
        with pd.ExcelWriter(safe_filename, engine='openpyxl') as writer:
            # Основная информация о машине
            car_df = pd.read_sql(f'SELECT * FROM public."Cars" WHERE car_id = {car_id}', engine)
            car_df.to_excel(writer, sheet_name='Автомобиль', index=False)
            print(f"  - Лист 'Автомобиль' создан")

            # Список связанных таблиц с запросами
            queries = {
                'Возмещения_ущерба': """
                SELECT cfd.*, d.surname, d.name, d.patronymic 
                FROM public."Compensation_for_damages" cfd
                LEFT JOIN public."Drivers" d ON cfd.driver_id = d.id
                WHERE cfd.car_id = {car_id}
                """,

                'Прочие_расходы': """
                SELECT oe.*, d.surname, d.name, d.patronymic, p.performer_name 
                FROM public."Other_expenses" oe
                LEFT JOIN public."Drivers" d ON oe.driver_id = d.id
                LEFT JOIN public."Performers" p ON oe.performer_id = p.id
                WHERE oe.car_id = {car_id}
                """,

                'Восстановление_после_ущерба': """
                SELECT rfd.*, d.surname, d.name, d.patronymic 
                FROM public."Recovery_from_damages" rfd
                LEFT JOIN public."Drivers" d ON rfd.driver_id = d.id
                WHERE rfd.car_id = {car_id}
                """,

                'Арендные_платежи': """
                SELECT rp.*, d.surname, d.name, d.patronymic 
                FROM public."Rent_payments" rp
                LEFT JOIN public."Drivers" d ON rp.driver_id = d.id
                WHERE rp.car_id = {car_id}
                """,

                'История_обслуживания': """
                SELECT sh.*, d.surname, d.name, d.patronymic, p.performer_name 
                FROM public."Service_history" sh
                LEFT JOIN public."Drivers" d ON sh.driver_id = d.id
                LEFT JOIN public."Performers" p ON sh.performer_id = p.id
                WHERE sh.car_id = {car_id}
                """,

                'Таксопарки': """
                SELECT tc.*, d.surname, d.name, d.patronymic 
                FROM public."Taxi_companys" tc
                LEFT JOIN public."Drivers" d ON tc.driver_id = d.id
                WHERE tc.car_id = {car_id}
                """
            }

            # Выполняем запросы и сохраняем в Excel
            for sheet_name, query in queries.items():
                try:
                    df = pd.read_sql(query.format(car_id=car_id), engine)
                    df.to_excel(writer, sheet_name=sheet_name, index=False)
                    print(f"  - Лист '{sheet_name}' создан ({len(df)} записей)")
                except Exception as e:
                    print(f"  Ошибка при создании листа '{sheet_name}': {str(e)}")

        print(f"\nОтчет для {car_info} успешно создан!")

    except Exception as e:
        print(f"Критическая ошибка: {e}")
    finally:
        if 'conn' in locals() and conn:
            cursor.close()
            conn.close()


if __name__=="__main__":
    main()