from datetime import datetime
from storage import load_data, save_data


def add_cigarette(price, brand):
    """Add a new cigarette entry."""

    data = load_data()

    entry = {
        "timestamp": datetime.now().isoformat(),
        "price": float(price),
        "brand": brand.strip()
    }

    data["history"].append(entry)

    save_data(data)


def get_history():
    """Return all smoking history."""
    data = load_data()
    return data["history"]


def get_total_smoked():
    """Return total cigarettes smoked."""
    return len(get_history())


def get_total_spent():
    """Return total money spent."""
    return sum(item["price"] for item in get_history())


def get_today_count():
    """Return today's cigarette count."""

    today = datetime.now().date()

    count = 0

    for item in get_history():
        smoke_date = datetime.fromisoformat(
            item["timestamp"]
        ).date()

        if smoke_date == today:
            count += 1

    return count


def get_today_spent():
    """Return today's spending."""

    today = datetime.now().date()

    total = 0

    for item in get_history():
        smoke_date = datetime.fromisoformat(
            item["timestamp"]
        ).date()

        if smoke_date == today:
            total += item["price"]

    return total


def get_recent_history(limit=10):
    """Return the latest smoking records."""

    history = sorted(
        get_history(),
        key=lambda x: x["timestamp"],
        reverse=True
    )

    return history[:limit]
def delete_entry(timestamp):
    """
    Delete a cigarette entry by its timestamp.
    """

    data = load_data()

    original_count = len(data["history"])

    data["history"] = [
        item
        for item in data["history"]
        if item["timestamp"] != timestamp
    ]

    save_data(data)

    return len(data["history"]) < original_count