from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

from .crm_mock import create_case, get_case
from .models import RequestIn, RequestOut, build_payload
from .rules import ValidationError, apply_business_rules

app = FastAPI(
    title="Request Workflow API",
    description="Demo de portfolio: solicitação → validação → payload → CRM mock.",
    version="1.0.0",
)


@app.get("/", include_in_schema=False)
def root() -> RedirectResponse:
    return RedirectResponse(url="/docs")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/requests", response_model=RequestOut)
def create_request(body: RequestIn) -> RequestOut:
    payload = build_payload(body)
    try:
        payload = apply_business_rules(payload)
    except ValidationError as exc:
        raise HTTPException(status_code=400, detail=exc.message) from exc

    case_id = create_case(payload)
    return RequestOut(
        status="accepted",
        case_id=case_id,
        payload_version=payload.version,
        triage_queue=payload.triage_queue,
        sla_hours=payload.sla_hours,
        created_at=datetime.now(timezone.utc),
    )


@app.get("/cases/{case_id}")
def read_case(case_id: str) -> dict:
    case = get_case(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Caso não encontrado")
    return case
