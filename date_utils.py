from datetime import datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

    try:
        BRASILIA_TIMEZONE = ZoneInfo("America/Sao_Paulo")
    except ZoneInfoNotFoundError:
        BRASILIA_TIMEZONE = timezone(timedelta(hours=-3))
except ImportError:
    BRASILIA_TIMEZONE = timezone(timedelta(hours=-3))


def brasilia_date(timestamp):
    """Return an ISO timestamp's calendar date in Brasília time."""
    parsed = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(BRASILIA_TIMEZONE).strftime("%Y-%m-%d")
