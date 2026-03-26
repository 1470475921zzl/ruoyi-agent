# Path3 Phase2 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a thin Python retrieval REST API on top of the existing Chroma index and let the Java chat flow call it as an optional knowledge-retrieval enhancement.

**Architecture:** Reuse the existing `python-langchain-pipeline` embedder and Chroma store instead of rebuilding retrieval logic. Keep Python limited to search-only responsibilities, then add a small Java retrieval client plus a guarded integration point in `AiChatServiceImpl` so retrieval can be enabled, disabled, and degraded independently from the current chat provider path.

**Tech Stack:** Python, FastAPI, Uvicorn, pytest, Java Spring Boot, existing RuoYi AI module

---

### Task 1: Add retrieval API configuration and Python service skeleton

**Files:**
- Modify: `ruoyi-aiagent/python-langchain-pipeline/pyproject.toml`
- Modify: `ruoyi-aiagent/python-langchain-pipeline/config/settings.example.yaml`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/api/__init__.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/api/server.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/api/routes.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/api/schemas.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/api/dependencies.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/tests/test_api_smoke.py`

- [x] Step 1: Write a failing test that boots the API app and checks that the retrieval route is registered.
- [x] Step 2: Add the minimal Python dependencies for the REST service, limited to `fastapi`, `uvicorn`, and the current test stack.
- [x] Step 3: Extend `settings.example.yaml` with `api.enabled`, `api.host`, and `api.port`.
- [x] Step 4: Create the FastAPI application skeleton without retrieval logic.
- [x] Step 5: Run `python -m pytest tests/test_api_smoke.py -v`.
- [x] Step 6: Commit the API scaffold slice.

### Task 2: Expose search-only retrieval route in Python

**Files:**
- Create: `ruoyi-aiagent/python-langchain-pipeline/app/api/service.py`
- Modify: `ruoyi-aiagent/python-langchain-pipeline/app/api/routes.py`
- Modify: `ruoyi-aiagent/python-langchain-pipeline/app/api/schemas.py`
- Modify: `ruoyi-aiagent/python-langchain-pipeline/app/api/dependencies.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/tests/test_api_search.py`

- [x] Step 1: Write failing tests for `POST /api/retrieval/search`, including empty-query validation and top-k result shape.
- [x] Step 2: Implement a retrieval service wrapper that reuses the existing embedder and `similarity_search()` logic.
- [x] Step 3: Make the API return only retrieval facts: `content`, `source_path`, `chunk_index`, `score`, `title`, and `doc_id`.
- [x] Step 4: Load the existing Chroma index once at startup instead of per request.
- [x] Step 5: Run `python -m pytest tests/test_api_search.py -v`.
- [x] Step 6: Commit the retrieval route slice.

### Task 3: Add Python service error handling and local run scripts

**Files:**
- Modify: `ruoyi-aiagent/python-langchain-pipeline/app/api/server.py`
- Modify: `ruoyi-aiagent/python-langchain-pipeline/app/api/routes.py`
- Create: `ruoyi-aiagent/python-langchain-pipeline/scripts/run_api.ps1`
- Modify: `ruoyi-aiagent/python-langchain-pipeline/README.md`
- Create: `ruoyi-aiagent/python-langchain-pipeline/tests/test_api_errors.py`

- [x] Step 1: Write failing tests for bad query, missing Chroma directory, and embedder/provider failure handling.
- [x] Step 2: Implement minimal HTTP error mapping: `400`, `502`, `503`, and `500`.
- [x] Step 3: Add a one-command Windows script to start the retrieval API locally.
- [x] Step 4: Update `README.md` with startup and manual verification instructions.
- [x] Step 5: Run `python -m pytest tests/test_api_errors.py -v`.
- [x] Step 6: Commit the Python service hardening slice.

### Task 4: Add Java retrieval configuration and DTOs

**Files:**
- Modify: `RuoYi-Vue-fast/src/main/resources/application.yml`
- Create: `RuoYi-Vue-fast/src/main/java/com/ruoyi/project/ai/config/AiRetrievalProperties.java`
- Create: `RuoYi-Vue-fast/src/main/java/com/ruoyi/project/ai/domain/AiRetrievalRequest.java`
- Create: `RuoYi-Vue-fast/src/main/java/com/ruoyi/project/ai/domain/AiRetrievalResult.java`
- Create: `RuoYi-Vue-fast/src/main/java/com/ruoyi/project/ai/domain/AiRetrievalResponse.java`
- Create: `RuoYi-Vue-fast/src/test/java/com/ruoyi/project/ai/config/AiRetrievalPropertiesTest.java`

- [x] Step 1: Write a failing test that binds the new retrieval properties from Spring configuration.
- [x] Step 2: Add `retrieval.enabled`, `retrieval.baseUrl`, `retrieval.timeoutMs`, and `retrieval.topK` to `application.yml`.
- [x] Step 3: Create the Java DTOs that mirror the Python retrieval API contract.
- [x] Step 4: Run the smallest targeted property-binding test.
- [x] Step 5: Commit the Java config and DTO slice.

### Task 5: Implement Java retrieval client and graceful degradation

**Files:**
- Create: `RuoYi-Vue-fast/src/main/java/com/ruoyi/project/ai/service/IAiRetrievalClient.java`
- Create: `RuoYi-Vue-fast/src/main/java/com/ruoyi/project/ai/service/impl/AiRetrievalClientImpl.java`
- Modify: `RuoYi-Vue-fast/src/main/java/com/ruoyi/project/ai/service/impl/AiChatServiceImpl.java`
- Create: `RuoYi-Vue-fast/src/test/java/com/ruoyi/project/ai/service/impl/AiRetrievalClientImplTest.java`
- Create: `RuoYi-Vue-fast/src/test/java/com/ruoyi/project/ai/service/impl/AiChatServiceRetrievalTest.java`

- [x] Step 1: Write a failing test for the retrieval client HTTP call, including timeout and failure behavior.
- [x] Step 2: Implement the smallest retrieval client using the existing project HTTP approach or a Spring standard client.
- [x] Step 3: Write a failing service test that verifies `AiChatServiceImpl` uses retrieval when enabled and falls back when retrieval fails.
- [x] Step 4: Integrate the retrieval client into `AiChatServiceImpl` without changing its main responsibility.
- [x] Step 5: Build Java-side context assembly from retrieval results before calling the existing provider.
- [x] Step 6: Run targeted Java tests for retrieval client and chat service integration.
- [x] Step 7: Commit the Java retrieval integration slice.

### Task 6: Update provider prompt assembly to accept retrieval context

**Files:**
- Modify: `RuoYi-Vue-fast/src/main/java/com/ruoyi/project/ai/provider/OpenAiCompatibleProvider.java`
- Modify: `RuoYi-Vue-fast/src/main/java/com/ruoyi/project/ai/domain/AiChatReference.java`
- Create: `RuoYi-Vue-fast/src/test/java/com/ruoyi/project/ai/provider/OpenAiCompatibleProviderTest.java`

- [x] Step 1: Write a failing test that verifies retrieval context can be rendered into the provider prompt without breaking existing FAQ references.
- [x] Step 2: Extend the prompt builder so retrieval results can be included as context while preserving current FAQ behavior.
- [x] Step 3: Keep the chat response shape stable for the frontend unless the approved design explicitly changes it.
- [x] Step 4: Run targeted provider tests.
- [x] Step 5: Commit the provider-context slice.

### Task 7: Run Python + Java end-to-end verification

**Files:**
- Modify: `ruoyi-aiagent/Documentation.md`
- Modify: `ruoyi-aiagent/task.md`
- Modify: `ruoyi-aiagent/Implement.md`
- Modify: `ruoyi-aiagent/contracts/api-contract.md`
- Modify: `ruoyi-aiagent/agent-rules/status-snapshot.md`

- [x] Step 1: Rebuild the Phase 1 index if needed and confirm `output/index_manifest.json` exists.
- [x] Step 2: Start the Python retrieval API locally and verify `POST /api/retrieval/search` returns top-k results.
- [x] Step 3: Start or reload the Java backend with retrieval enabled.
- [x] Step 4: Verify one success path: Java chat request uses retrieval results and still gets a final answer from the existing chat provider.
- [x] Step 5: Verify one degradation path: stop or break the Python retrieval API and confirm Java falls back to the original pure chat behavior.
- [x] Step 6: Record commands, outputs, and caveats in `Documentation.md`.
- [x] Step 7: Sync `task.md`, `Implement.md`, `contracts/api-contract.md`, and `status-snapshot.md` with the real outcome.
- [x] Step 8: Commit the verification and documentation slice.
