# Jira Agent Demo API

A simple FastAPI application used as the target repository for the Jira GitHub AI Developer agent.

## Endpoints

- `GET /health` — Health check
- `GET /customers/` — List all customers
- `GET /customers/{id}` — Get a customer by ID
- `POST /customers/` — Create a new customer
- `DELETE /customers/{id}` — Delete a customer

## Setup

```bash
pip install -e ".[dev]"
```

## Running

```bash
uvicorn app.main:app --reload
```

## Testing

```bash
pytest
```
