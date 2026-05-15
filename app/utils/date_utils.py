from datetime import datetime, timezone

def utc_now_to_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()

print(utc_now_to_iso())