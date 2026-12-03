# Сервис бронирования компьютерных аудиторий (`classroom_booking`)

Учебный проект по практической работе №1 «Разработка структуры проекта».
Проект демонстрирует структуру Python-пакета, размещение исходного кода
и автоматизированных тестов.

## 1. Назначение

Функция `calculate_booking_cost(hours)` рассчитывает стоимость бронирования
компьютерной аудитории. Один час стоит 200 рублей. При нулевом или
отрицательном количестве часов стоимость равна нулю.

## 2. Установка

Создать виртуальное окружение:

```bash
python -m venv .venv
```

Активировать окружение.

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Установить зависимости и проект:

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

## 3. Запуск

```bash
python -m classroom_booking.main
```

## 4. Тестирование

```bash
python -m pytest
```

## 5. Автор

Студент группы С7124К
ФИО студента: Рыбин С.С.