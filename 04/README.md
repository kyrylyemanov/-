# Інтеграційне тестування

https://private-user-images.githubusercontent.com/233609913/687727544-fd33365b-bb44-4b5e-b935-e780337bb7cc.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTcxODM3OTcsIm5iZiI6MTc5NzE4MzQ5NywicGF0aCI6Ii8yMzM2MDk5MTMvNjg3NzI3NTQ0LWZkMzMzNjViLWJiNDQtNGI1ZS1iOTM1LWU3ODAzMzdiYjdjYy5wbmc_WC1BbXotQWxnb3JpdGhtPUFXUzQtSE1BQy1TSEEyNTYmWC1BbXotQ3JlZGVudGlhbD1BS0lBVkNPRFlMU0E1M1BRSzRaQSUyRjIwMjYxMjEzJTJGdXMtZWFzdC0xJTJGczMlMkZhd3M0X3JlcXVlc3QmWC1BbXotRGF0ZT0yMDI2MTIxM1QxNzM4MTdaJlgtQW16LUV4cGlyZXM9MzAwJlgtQW16LVNpZ25hdHVyZT01NzUwOWQ3NTcwNjkyYThhNTQ4YjMyOTQwZjc5NDJkOTgzY2QwN2U4NGY5MTQwMmUwY2E0NzkzODEwZGIzYzZkJlgtQW16LVNpZ25lZEhlYWRlcnM9aG9zdCZyZXNwb25zZS1jb250ZW50LXR5cGU9aW1hZ2UlMkZwbmcifQ.uxDY5C7TREvSVOWIgX77EkucEKgZe4EjKJ5PpTxsr9A

## Звіт до роботи

### Тема

Інтеграційне тестування невеликого Flask-застосунку.

### Мета роботи

Перевірити повний сценарій взаємодії HTTP-маршрутів, SQLite-бази даних та JSON-файлу експорту.

---

### Виконання роботи

У [app.py](app.py) створено Flask-застосунок із маршрутами:

- `GET /tasks` — повертає список завдань;
- `POST /tasks` — перевіряє поле `title`, створює запис і оновлює JSON-файл;
- `DELETE /tasks/<task_id>` — видаляє запис і повторно експортує решту завдань.

Функції `init_db` і `export_tasks` працюють із переданими тимчасовими шляхами або використовують стандартні `tasks.db` і `tasks.json`.

У [test_app.py](test_app.py) додано перевірки:

- HTTP-відповідей `200`, `201` і `400`;
- фактичного запису та видалення даних у SQLite;
- списку завдань у JSON-файлі;
- порожньої бази;
- перезапису пошкодженого JSON-файлу;
- порядку створення двох завдань;
- запиту видалення невідомого завдання.

#### Встановлення залежностей

```powershell
cd "example/testing/04_integration_testing"
python -m pip install -r requirements-dev.txt
```

#### Запуск тестів

```powershell
pytest -v
pytest test_app.py::test_create_task_updates_http_database_and_json -v
```

#### Результати

Після запуску повного набору очікуваний результат — усі інтеграційні тестові перевірки пройдено:

```text
pytest -v
============================= test session starts =============================
11 passed in 1.30s
```

Кожна перевірка використовує тимчасову папку `tmp_path`, окремий файл SQLite і окремий JSON-файл. Робочу базу даних користувача тести не змінюють.

---

### Висновок

- **Що зроблено:** реалізовано маршрути Flask, SQLite-сховище, JSON-експорт і видалення завдань.
- **Чи досягнуто мети:** так, перевірено взаємодію HTTP, бази даних і файлової системи.
- **Що нового дізнався:** як створювати тимчасову SQLite-базу й тимчасовий JSON-файл у інтеграційних тестах.
- **Чи відповів на всі питання:** так, перевірено HTTP-статуси, вміст JSON-відповідей, дані SQLite й експорт.
- **Чи виконано завдання:** так, реалізовано базові й індивідуальні перевірки.
- **Чи виникли складнощі:** складнощі полягали в узгодженні тимчасових шляхів для обох компонентів; їх вирішено через fixture і параметри створення застосунку.
- **Відгук про формат:** інтеграційний підхід наочно показує взаємодію компонентів програма.
- **Побажання:** для подальших робіт можна додати автентифікацію або тестування помилок SQLite.
