# Request Workflow API

Demo pública de um fluxo **solicitação → validação → payload estruturado → caso em CRM mock**.

Mostra o tipo de automação operacional que construo: formulários com regras, contratos de dados versionados e integração com sistemas de atendimento — sem acoplar a nenhum produto ou empresa específica.

## Stack

- Python 3.11+
- FastAPI + Pydantic v2
- Uvicorn

## O que este repo demonstra

- Validação de entrada com mensagens claras para o solicitante
- Contrato de payload versionado (`REQUEST_PAYLOAD_V1`)
- Cliente CRM mock (criar caso, anexar metadados, retornar ID)
- Separação entre camada HTTP, regras de negócio e integração

## Subir localmente

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8080
```

Abra: http://127.0.0.1:8080/docs

## Exemplo rápido

```bash
curl -X POST http://127.0.0.1:8080/requests \
  -H "Content-Type: application/json" \
  -d "{\"customer_name\":\"Ana Silva\",\"email\":\"ana@example.com\",\"category\":\"billing\",\"subject\":\"Ajuste de fatura\",\"details\":\"Valor divergente no mês 03.\",\"priority\":\"normal\"}"
```

## Estrutura

```
app/
  main.py
  models.py
  rules.py
  crm_mock.py
```

## Licença

MIT — código de demonstração para portfolio.
