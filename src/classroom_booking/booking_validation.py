def is_valid_booking_period(start_hour, end_hour):

    if not isinstance(start_hour, int) or isinstance(start_hour, bool):
        return False

    if not isinstance(end_hour, int) or isinstance(end_hour, bool):
        return False

    return 0 <= start_hour < end_hour <= 24
