from datetime import datetime, timezone
from itertools import count

from .models import StructuredPayload

_case_seq = count(1001)
_STORE: dict[str, dict] = {}


def create_case(payload: StructuredPayload) -> str:
    case_id = f"CASE-{next(_case_seq)}"
    _STORE[case_id] = {
        "case_id": case_id,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "payload": payload.model_dump(mode="json"),
        "status": "open",
    }
    return case_id


def get_case(case_id: str) -> dict | None:
    return _STORE.get(case_id)
