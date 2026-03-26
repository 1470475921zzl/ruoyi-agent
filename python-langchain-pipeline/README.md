# Path3 Pipeline

Offline ingest pipeline and local retrieval API for `ruoyi-aiagent` Path3.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```powershell
python -m pip install -e .
```

3. Copy `config/settings.example.yaml` to `config/settings.yaml` and fill in:
   - `knowledge_docs_dir`
   - `chroma_persist_dir`
   - `embedding.base_url`
   - `embedding.api_key`
   - `embedding.model`

`config/settings.yaml` is a local runtime file. Do not commit it.

Google AI Studio example:
- `embedding.base_url`: `https://generativelanguage.googleapis.com/v1beta/openai/`
- `embedding.model`: `gemini-embedding-001`

## Run Ingest

```powershell
python -m app.ingest --settings config/settings.yaml
```

Expected output:
- Chroma data written to `output/chroma`
- Manifest written to `output/index_manifest.json`

## Run Query Demo

```powershell
python -m app.query_demo.run_query --settings config/settings.yaml "Where is user management?"
```

Expected output:
- Top-k chunks with `source_path`, `chunk_index`, `distance`, and content preview

## Run Local Retrieval API

```powershell
python -m uvicorn app.api.server:create_app --factory --host 127.0.0.1 --port 9001
```

Or on Windows:

```powershell
.\scripts\run_api.ps1 -Settings config/settings.example.yaml -Host 127.0.0.1 -Port 9001
```

Expected behavior:
- API listens on `http://127.0.0.1:9001`
- Route `POST /api/retrieval/search` is available
- Service returns `503` if the local Chroma index has not been built yet

Example verification:

```powershell
$body = '{"query":"Where is user management?","top_k":1}'
Invoke-WebRequest -UseBasicParsing `
  -Headers @{ 'Content-Type' = 'application/json' } `
  -Uri 'http://127.0.0.1:9001/api/retrieval/search' `
  -Method POST `
  -Body $body
```

Expected output:
- HTTP `200` with `query` and `results[]`
- Each result includes `content`, `source_path`, `chunk_index`, `score`, `title`, and `doc_id`
