"""Spaced repetition scheduling helpers for entrance exam study."""

REVIEW_INTERVALS_DAYS = (1, 3, 7, 14, 30)


def review_schedule(start_day: int) -> list[int]:
    """Return the days on which an item learned on start_day should be reviewed."""
    return [start_day + interval for interval in REVIEW_INTERVALS_DAYS]


def next_review_day(start_day: int, today: int) -> int | None:
    """Return the next scheduled review day, or None if the cycle is complete."""
    for day in review_schedule(start_day):
        if day >= today:
            return day
    return None


if __name__ == "__main__":
    print(review_schedule(0))
