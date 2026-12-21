from .models import Priority, RequestIn, StructuredPayload, build_payload


BLOCKED_DOMAINS = {"spam.test", "blocked.example"}


class ValidationError(Exception):
    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


def apply_business_rules(payload: StructuredPayload) -> StructuredPayload:
    domain = str(payload.email).split("@")[-1].lower()
    if domain in BLOCKED_DOMAINS:
        raise ValidationError(f"Domínio de e-mail não permitido: {domain}")

    if payload.priority == Priority.high:
        payload.triage_queue = "fast-track"
        payload.sla_hours = 4
    elif payload.category.value == "billing":
        payload.triage_queue = "finance-ops"
        payload.sla_hours = 8
    else:
        payload.triage_queue = "general-support"
        payload.sla_hours = 24

    if "urgente" in payload.subject.lower() and payload.priority != Priority.high:
        payload.priority = Priority.high
        payload.triage_queue = "fast-track"
        payload.sla_hours = 4

    return payload


def validate_request(data: RequestIn) -> StructuredPayload:
    return apply_business_rules(build_payload(data))
