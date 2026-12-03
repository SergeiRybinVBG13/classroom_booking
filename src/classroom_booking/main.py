from classroom_booking import calculate_booking_cost


def main() -> None:
    hours = 2
    cost = calculate_booking_cost(hours)

    print("Сервис бронирования компьютерных аудиторий")
    print(f"Количество часов: {hours}")
    print(f"Стоимость бронирования: {cost} руб.")


if __name__ == "__main__":
    main()
