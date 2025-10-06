ЛАБА 1: Git + Фібоначчі (швидкий старт)

1) Створення локального репо
   git init
   git add .
   git commit -m "initial commit"

2) GitHub (новий порожній репозиторій)
   git branch -M main
   git remote add origin https://github.com/<user>/<repo>.git
   git push -u origin main

3) Перевірка історії
   git log --oneline

4) Запуск Фібоначчі
   python3 fibonacci.py 10     # результат: 55

Дата шаблону: 2025-10-06
