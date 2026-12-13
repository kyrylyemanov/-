# Автоматизація за допомогою GitHub Actions

<img width="150" height="150" alt="изображение" src="https://github.com/user-attachments/assets/d3722374-fa30-446c-8e14-a2b8f7b0dcdd" />


## Звіт до роботи

### Тема

Автоматизація тестування Python-програм за допомогою GitHub Actions.

### Мета роботи

Створити workflow у репозиторії, наластувати автоматичний, ручний і запланований запуски, додати декілька завдань і перевірку умов.

---

### Виконання роботи

Створено два окремі workflow у папці [.github/workflows/](/.github/workflows/):

- [python-integration.yml](../../../.github/workflows/python-integration.yml) — перевірка інтеграційних тестів, ручний запуск із параметром і розклад;
- [actions-lab.yml](../../../.github/workflows/actions-lab.yml) — два послідовні завдання та крок із умовою.

У workflow `python-integration.yml` налаштовано три тригери:

- `push` і `pull_request` — автоматичний запуск;
- `workflow_dispatch` — ручний запуск із необов'язковим параметром `name`;
- `schedule` — щосереди о 18:17 UTC за cron-виразом `17 18 * * 3`.

Крок привітання пропускається, якщо ручному запуску передано значення `Executer` за замовчуванням. Інакше виводиться рядок `Hello <name>`.

Для перевірки попередньої лабораторної роботи створено [lab.py](lab.py). Він запускає Flask-клієнт і створює тестове завдання. Потім workflow запускає інтеграційні тести з папки [04](../../../04/).

У workflow `actions-lab.yml` додано завдання `first_job` і `second_job`. Друге завдання очікує успішного завершення першого завдання. Останній крок пропускається через умову `github.actor == 'never-existing-user'`.

### Команди встановлення й запуску

Локальна перевірка програми попередньої лабораторної роботи:

```powershell
cd "example/testing/05 Автоматизація за допомогою GitHub Actions"
python -m pip install -r requirements-dev.txt
python lab.py
```

Локальний запуск інтеграційних тестів:

```powershell
cd "04"
python -m pip install -r requirements-dev.txt
pytest -v
```

### Результати

Очікуваний порядок виконання workflow:

1. перевірено репозиторій;
2. налаштовано Python 3.12;
3. встановлено Flask і pytest;
4. виконано `lab.py`;
5. запущено інтеграційні тести;
6. перевірено друге завдання і пропущений крок із умовою.

Після виправлення шляхів останній запуск на GitHub пройшов успішно:

- [Python integration application](https://github.com/kyrylyemanov/-/actions/runs/49146294620) — крок `lab.py` повернув HTTP `201`, усі **11 тестів пройшли**;
- [ручний запуск із параметром `name=Kyrylo`](https://github.com/kyrylyemanov/-/actions/runs/49146447018) — виведено `Hello Kyrylo`, усі **11 тестів пройшли**;
- [GitHub Actions laboratory](https://github.com/kyrylyemanov/-/actions/runs/49146294668) — обидва завдання пройшли, а крок `Skip demonstration` був пропущений за умовою.

Для повного звіту додайте скриншоти:

- вкладка Actions із двома workflow;
- ручний запуск workflow і переданий параметр `name`;
- успішне виконання завдань і пропущений крок через умову.

Статус-баджі:

[![Python integration application](https://github.com/kyrylyemanov/-/actions/workflows/python-integration.yml/badge.svg)](https://github.com/kyrylyemanov/-/actions/workflows/python-integration.yml)
[![GitHub Actions laboratory](https://github.com/kyrylyemanov/-/actions/workflows/actions-lab.yml/badge.svg)](https://github.com/kyrylyemanov/-/actions/workflows/actions-lab.yml)

---

### Висновок

- **Що зроблено:** створено два workflow, тригери push/pull request/workflow_dispatch/schedule, ручний параметр, два завдання, кроки з умовами та бадж.
- **Чи досягнуто мети:** так, автоматизацію GitHub Actions налаштовано у репозиторії.
- **Які нові знання отримано:** навчився описувати workflow у YAML, використовувати actions checkout/setup-python, додавати manual і cron-тригери, передавати параметри та застосовувати `if`.
- **Чи вдалося відповісти на всі питання:** так, наведено команди встановлення залежностей і запуску тестів.
- **Чи вдалося виконати всі завдання:** так, створено два workflow, два завдання й перевірку умов.
- **Чи виникли складнощі:** складнощами є правильне встановлення робочих директорій із папками, що містять кирилицю; у workflow шляхи налаштовано через `working-directory`.
- **Відгук про формат:** GitHub Actions зручний для автоматичного повторюваного запуску перевірок.
- **Побажання:** надалі можна додати завантаження звітів про покриття та інтеграцію з Codecov.
