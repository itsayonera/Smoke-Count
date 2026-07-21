from datetime import datetime


def format_currency(amount):
    """
    Format amount as Bangladeshi Taka.
    """
    return f"{amount:,.2f} BDT"


def format_datetime(timestamp):
    """
    Convert ISO timestamp to a readable format.
    """

    dt = datetime.fromisoformat(timestamp)

    return dt.strftime("%d %b %Y • %I:%M %p")


def format_date(timestamp):
    """
    Return only the date.
    """

    dt = datetime.fromisoformat(timestamp)

    return dt.strftime("%d %b %Y")


def format_time(timestamp):
    """
    Return only the time.
    """

    dt = datetime.fromisoformat(timestamp)

    return dt.strftime("%I:%M %p")


def get_greeting():
    """
    Return greeting based on current time.
    """

    hour = datetime.now().hour

    if hour < 12:
        return "Good Morning"

    if hour < 17:
        return "Good Afternoon"

    if hour < 21:
        return "Good Evening"

    return "Good Night"


def calculate_average_cost(total_spent, total_smoked):
    """
    Average cost per cigarette.
    """

    if total_smoked == 0:
        return 0

    return round(total_spent / total_smoked, 2)


def calculate_savings(reduced_per_day, average_price, days=30):
    """
    Estimate monthly savings.
    """

    return round(reduced_per_day * average_price * days, 2)


def empty_history(history):
    """
    Check if history is empty.
    """

    return len(history) == 0