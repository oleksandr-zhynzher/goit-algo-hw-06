#!/bin/bash

# Скрипт для запуску програми з віртуальним середовищем

# Перевірка чи існує віртуальне середовище
if [ ! -d "venv" ]; then
    echo "Створення віртуального середовища..."
    python3 -m venv venv
    echo "Встановлення залежностей..."
    source venv/bin/activate
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

# Запуск програми
python task1.py

# Деактивація віртуального середовища
deactivate
