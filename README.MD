
<center>
<img src="taxi.png" alt="alt text" style="width:300px;height:300px;">

# TAXI COMPANY MANAGER BOT

</center>

Telegram‑бот для автоматизации управления таксопарком: автомобили, водители, аренда, платежи, расходы, медиа‑архив и аналитика доходности.

## ✨ Возможности
- Управление автомобилями и водителями
- Учёт арендных платежей
- Учёт расходов, обслуживания, ущерба
- Хранение фото/видео по авто и водителям
- Аналитика доходности
- Управление выходными водителей
- Интеграция с PostgreSQL и Redis
- Полностью асинхронная архитектура


## Требования
- Python 3.10+
- Aiogram 3.2
- SQLAlchemy 2.0 (async)
- PostgreSQL + asyncpg
- Redis (FSM)
- Alembic
- aiohttp
- Docker / docker-compose

## Установка
1. Скопируйте репозиторий:
   ```
   git clone https://github.com/bbilyu/TaxiCompany_ru
   ```
2. Перейдите в каталог проекта:
   ```
   cd TaxiCompany_ru
   ```
3. Установите необходимые пакеты:
   ```
   pip install -r requirements.txt
   ```

## Конфигурация
Переименуйте файл `.env.dist` в корневом каталоге в `.env.` и заполните необходимые данные.

## Использование
Запустите бота следующей командой:
```
python bot.py
```

## Вклад в проект
Если вы хотите внести свой вклад в развитие проекта, вы можете сделать следующее:

1.Реализовать дополнительные функции, улучшить существующий код или исправить ошибки, создав Pull Request на GitHub.

2.Отправить автору проекта предложения по улучшению или сообщить о найденных ошибках.

## Лицензия
[MIT](https://opensource.org/license/mit/)

## Автор
[<img align="left" alt="instagram" width="50px" src="https://img.icons8.com/clouds/2x/instagram-new--v3.png" />][instagram]
[<img align="left" alt="itelegram" width="50px" src="https://img.icons8.com/clouds/2x/telegram-app.png" />][telegram]
[<img align="left" alt="itelegram" width="50px" src="https://img.icons8.com/clouds/2x/github" />][github]

[instagram]: https://www.instagram.com/keepcalmaboss/
[telegram]: https://t.me/keepcalmaboss
[github]: https://github.com/bbilyu