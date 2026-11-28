# Лабораторная работа 2. Технологии анализа данных Datamining

## Задачи

- `task1_attendance.py` — выбросы посещаемости (IQR)
- `task2_expenses.py` — переводы, чтобы расходы стали равными
- `task3_pizza.py` — разбор заказов пиццерии
- `task4_mbox.py` — самый активный автор в mbox

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python task1_attendance.py < data/task1_sample.txt
python task2_expenses.py < data/task2_sample.txt
python task3_pizza.py data/pizza_orders.txt
python task4_mbox.py
```
