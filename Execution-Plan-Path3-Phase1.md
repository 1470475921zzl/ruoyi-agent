# Path3 Phase1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a runnable offline knowledge-ingest pipeline under `ruoyi-aiagent` that reads `md/txt/pdf`, splits content, generates embeddings through an OpenAI-compatible endpoint, stores vectors in local Chroma, and supports a local top-k query demo.

**Architecture:** Keep Phase 1 strictly offline and separate from the Java online chat flow. Implement a lightweight but extensible structure with `loader / splitter / embedder / store / query_demo`; the first version only supports full index rebuild, but configuration, store interfaces, and `index_manifest.json` must leave room for later incremental updates.

**Tech Stack:** Python, LangChain, langchain-openai, Chroma, pytest

---

### Task 1: Scaffold the Python pipeline project

**Files:**
- Create: `ruoyi-aiagent/python-langchain-pipeline/pyproject.toml`
- Create: `ruoyi-aiagent/python-langchain-pipeline/README.md`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/__init__.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/main.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/config/settings.example.yaml`
- Create: `ruoyi-aiagent/python-langchain-pipeline/scripts/ingest.ps1`
- Create: `ruoyi-aiagent/python-langchain-pipeline/scripts/query_demo.ps1`
- Create: `ruoyi-aiagent/python-langchain-pipeline/tests/test_smoke.py`

- [ ] Step 1: Create the directory skeleton under `app/`, `config/`, `scripts/`, `tests/`, and `output/`.
- [ ] Step 2: Write `pyproject.toml` with pinned Phase 1 dependencies: `langchain`, `langchain-openai`, `chromadb`, `pypdf`, `pyyaml`, `pytest`.
- [ ] Step 3: Keep `LiteLLM` out of Phase 1 dependencies. If it appears later, pin an explicit safe version and exclude `1.82.7` and `1.82.8`.
- [ ] Step 4: Add `settings.example.yaml` with `knowledge_docs_dir`, `chroma_persist_dir`, `embedding.base_url`, `embedding.api_key`, `embedding.model`, `chunk_size`, `chunk_overlap`, and `top_k`.
- [ ] Step 5: Add a smoke test that imports the package entrypoint and verifies the settings file can be loaded.
- [ ] Step 6: Run `pytest ruoyi-aiagent/python-langchain-pipeline/tests/test_smoke.py -v`.
- [ ] Step 7: Commit the scaffold changes.

### Task 2: Add sample inputs and file discovery

**Files:**
- Create: `ruoyi-aiagent/knowledge-docs/README.md`
- Create: `ruoyi-aiagent/knowledge-docs/sample-guide.md`
- Create: `ruoyi-aiagent/knowledge-docs/sample-faq.txt`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/loader/discovery.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/loader/models.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/tests/test_loader_discovery.py`

- [ ] Step 1: Add sample `md` and `txt` files under `knowledge-docs/` and document where future `pdf` files should be placed.
- [ ] Step 2: Implement file discovery that recursively scans `knowledge-docs/` and filters to `md`, `txt`, and `pdf`.
- [ ] Step 3: Define a small loader-side document model containing source path, file type, title, raw text, and file updated time.
- [ ] Step 4: Write tests covering supported file discovery and ignoring unsupported extensions.
- [ ] Step 5: Run `pytest ruoyi-aiagent/python-langchain-pipeline/tests/test_loader_discovery.py -v`.
- [ ] Step 6: Commit the loader discovery slice.

### Task 3: Implement document loading for md/txt/pdf

**Files:**
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/loader/file_loader.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/loader/__init__.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/tests/test_loader_file_loader.py`

- [ ] Step 1: Write failing tests for loading `md`, `txt`, and `pdf` into the common document model.
- [ ] Step 2: Implement the minimal loaders using lightweight text reads for `md/txt` and a PDF loader for `pdf`.
- [ ] Step 3: Normalize path separators and timestamps so metadata remains stable on Windows.
- [ ] Step 4: Run `pytest ruoyi-aiagent/python-langchain-pipeline/tests/test_loader_file_loader.py -v`.
- [ ] Step 5: Commit the document loading slice.

### Task 4: Implement splitting and metadata enrichment

**Files:**
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/splitter/chunker.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/splitter/__init__.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/tests/test_splitter_chunker.py`

- [ ] Step 1: Write failing tests for chunk generation with configurable `chunk_size` and `chunk_overlap`.
- [ ] Step 2: Implement chunking with defaults inside the agreed range: `chunk_size=600`, `chunk_overlap=100`.
- [ ] Step 3: Enrich every chunk with `doc_id`, `source_path`, `file_type`, `chunk_index`, `title`, and `updated_at`.
- [ ] Step 4: Derive `doc_id` from the file path so repeated full rebuilds remain stable.
- [ ] Step 5: Run `pytest ruoyi-aiagent/python-langchain-pipeline/tests/test_splitter_chunker.py -v`.
- [ ] Step 6: Commit the splitter slice.

### Task 5: Implement the OpenAI-compatible embedder

**Files:**
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/embedder/client.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/embedder/__init__.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/tests/test_embedder_client.py`

- [ ] Step 1: Write tests for building an embedder client from config without leaking the API key in logs or exceptions.
- [ ] Step 2: Implement an embedder wrapper around `langchain-openai` using the configured `base_url`, `api_key`, and `model`.
- [ ] Step 3: Keep the interface small: one method that accepts text chunks and returns vectors.
- [ ] Step 4: Run `pytest ruoyi-aiagent/python-langchain-pipeline/tests/test_embedder_client.py -v`.
- [ ] Step 5: Commit the embedder slice.

### Task 6: Implement Chroma store and full rebuild ingest

**Files:**
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/store/chroma_store.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/store/manifest.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/ingest.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/tests/test_store_manifest.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/tests/test_ingest_pipeline.py`

- [ ] Step 1: Write failing tests for `reset_collection()`, `upsert_documents()`, `similarity_search()`, and manifest writing.
- [ ] Step 2: Implement Chroma persistence under `output/` with a deterministic collection name from config.
- [ ] Step 3: Implement the full rebuild flow: discover files, load, split, reset collection, embed, upsert, write `output/index_manifest.json`.
- [ ] Step 4: Make the manifest include ingest time, document count, chunk count, embedding model, and collection name.
- [ ] Step 5: Run `pytest ruoyi-aiagent/python-langchain-pipeline/tests/test_store_manifest.py ruoyi-aiagent/python-langchain-pipeline/tests/test_ingest_pipeline.py -v`.
- [ ] Step 6: Commit the store and ingest slice.

### Task 7: Add query demo and end-to-end verification

**Files:**
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/query_demo/run_query.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/tests/test_query_demo.py`
- Modify: `ruoyi-aiagent/python-langchain-pipeline/README.md`
- Modify: `ruoyi-aiagent/python-langchain-pipeline/scripts/ingest.ps1`
- Modify: `ruoyi-aiagent/python-langchain-pipeline/scripts/query_demo.ps1`

- [ ] Step 1: Write a failing test that expects top-k results with source path and chunk index.
- [ ] Step 2: Implement `query_demo` so it accepts a question and returns top-k chunks, source file, chunk index, and similarity score.
- [ ] Step 3: Update the PowerShell scripts so Windows execution is one command for ingest and one command for query.
- [ ] Step 4: Document the full reproduce flow in `README.md`, including environment variables and expected outputs.
- [ ] Step 5: Run `pytest ruoyi-aiagent/python-langchain-pipeline/tests/test_query_demo.py -v`.
- [ ] Step 6: Run one end-to-end manual verification:
  - Ingest `knowledge-docs/`
  - Confirm `output/index_manifest.json` exists
  - Run a sample query and confirm top-k output is readable
- [ ] Step 7: Commit the query and documentation slice.

### Task 8: Sync project-level documentation after implementation

**Files:**
- Modify: `ruoyi-aiagent/Documentation.md`
- Modify: `ruoyi-aiagent/task.md`
- Modify: `ruoyi-aiagent/agent-rules/status-snapshot.md`
- Modify: `ruoyi-aiagent/Plan.md` if implementation details force a design change

- [ ] Step 1: Record actual commands run, verification results, and any Windows-specific issues in `Documentation.md`.
- [ ] Step 2: Mark completed Phase 1 tasks in `task.md`.
- [ ] Step 3: Update `status-snapshot.md` so a new agent window restores the latest real state.
- [ ] Step 4: If implementation differs from the approved design, update `Plan.md` first, then document the reason.
- [ ] Step 5: Commit the documentation sync.
