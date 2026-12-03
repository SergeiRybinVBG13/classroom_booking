from classroom_booking.booking_validation import is_valid_booking_period
from classroom_booking.service import calculate_booking_cost


def book_classroom(start_hour, end_hour):

    if not is_valid_booking_period(start_hour, end_hour):
        return {
            "success": False,
            "message": "Некорректный период бронирования"
        }

    duration = end_hour - start_hour
    cost = calculate_booking_cost(duration)

    return {
        "success": True,
        "duration": duration,
        "cost": cost
    }
