# Ruoyi AI Agent 执行记录

## 已完成阶段
- 2026-03-24：完成 AI 客服一期代码、前端页面、后端接口与 Docker 运行态联调。
- 2026-03-24：完成导航型教程助手一期最小闭环，新增导航表、scorer、resolver、service、mapper，并完成真实问法验证。

## 路径三第一阶段执行记录
- 2026-03-25：确认路径三为当前主优先级，冻结第一阶段目标为离线知识构建 pipeline。
- 2026-03-25：完成 `python-langchain-pipeline` 脚手架、示例配置、PowerShell 脚本与 smoke test。
- 2026-03-25：完成 `knowledge-docs/` 示例文档与 `loader` 的 `md / txt / pdf` 读取能力。
- 2026-03-25：完成 `splitter` metadata 补齐、`embedder` 封装、`store` Chroma 持久化与 `output/index_manifest.json` 输出。
- 2026-03-25：完成 `query_demo`、README 复现说明与本地闭环验证。
- 2026-03-25：本地验证通过：
  - `python -m pytest tests -v` -> `8 passed`
  - `python -m pip install -e . --no-deps` -> 成功
  - FakeEmbedder 手工 ingest + query -> 成功

## CLIProxy 与 embeddings 排查结论
- 2026-03-25：验证 `http://127.0.0.1:8317/v1`：
  - `GET /v1/models` 成功
  - `POST /v1/chat/completions` 成功
  - `POST /v1/embeddings` 返回 `404`
- 结论：
  - 该地址可用于 chat
  - 不可用于路径三第一阶段 embedding
  - 问题不在模型名，而在代理链路未提供可用的 `/v1/embeddings`
- 2026-03-25：修改外部 `CLIProxy` 配置后再次验证：
  - `/v1/models` 已能列出 `gemini-embedding-1`
  - `/v1/embeddings` 仍返回 `404`
- 最终结论：
  - 当前 CLIProxy 方案不能作为路径三 embedding 入口

## Google AI Studio 验证结论
- 2026-03-25：切换为 Google AI Studio 官方 OpenAI 兼容入口：
  - `baseUrl=https://generativelanguage.googleapis.com/v1beta/openai/`
  - 有效模型：`gemini-embedding-001`
  - `gemini-embedding-1` 不可用
- 2026-03-25：发现 `langchain-openai` 对 Google 该接口的 `embed_documents()` 调用不兼容，会返回 `501 UNIMPLEMENTED`。
- 2026-03-25：已调整 `app/embedder/client.py`：
  - 当 `base_url` 指向 `generativelanguage.googleapis.com` 时，改走原生 `openai` client 的 `embeddings.create()`
- 2026-03-25：真实运行态验证通过：
  - 直接 embedding 接口成功返回 `3072` 维向量
  - 真实 ingest 成功，`document_count=3`
  - 真实 query 成功，能返回 top-k 片段与来源文件
  - 自动化测试更新为 `python -m pytest tests -v -> 9 passed`

## 路径三第二阶段设计冻结
- 2026-03-25：确认第二阶段路线为“Python 检索 API + Java REST 调用”。
- 2026-03-25：确认第二阶段范围：
  - Python 只做检索，不生成最终答案
  - Java 保持主聊天链路
  - 检索失败时 Java 自动降级回原有纯 chat
- 2026-03-25：确认第二阶段默认接口为：
  - `POST /api/retrieval/search`
- 2026-03-25：已输出第二阶段实施计划：
  - `Execution-Plan-Path3-Phase2.md`

## 路径三第二阶段实施记录
- 2026-03-25：完成 Python retrieval API 的 Task 1 到 Task 3：
  - 新增 `app/api/server.py`、`routes.py`、`schemas.py`、`dependencies.py`、`service.py`
  - `create_app()` 已支持创建本地检索 API 应用
  - 已暴露 `POST /api/retrieval/search`
  - 已增加 `api.enabled / api.host / api.port` 配置
  - 已新增 `scripts/run_api.ps1`
  - 已更新 `README.md`，补充本地 API 启动与验证方式
- 2026-03-25：完成 Python retrieval API 错误语义：
  - 空 query -> `400`
  - Chroma 索引未准备好 -> `503`
  - embedding 失败 -> `502`
- 2026-03-25：完成 Java Task 4：
  - 新增 `AiRetrievalProperties`
  - 新增 `AiRetrievalRequest / AiRetrievalResult / AiRetrievalResponse`
  - 在 `application.yml` 新增 `retrieval.enabled / base-url / timeout-ms / top-k`
- 2026-03-25：本轮验证结果：
  - `python -m pytest tests/test_api_smoke.py tests/test_api_search.py tests/test_api_errors.py -v` -> `5 passed`
  - `python -m pytest tests -v` -> `14 passed`
  - `mvn -Dtest=AiRetrievalPropertiesTest test` -> 成功
- 2026-03-25：当前第二阶段尚未完成的部分：
  - Java retrieval REST client
  - `AiChatServiceImpl` 检索增强接入
  - 成功链路与失败降级链路的端到端联调
- 2026-03-25：完成 Java Task 5 / Task 6：
  - 新增 `IAiRetrievalClient` 与 `AiRetrievalClientImpl`
  - `AiChatServiceImpl` 已接入可选 retrieval 调用，retrieval 失败时自动降级回原有纯 chat 路径
  - `OpenAiCompatibleProvider` 已支持同时拼装 FAQ 引用与 retrieval 片段上下文
  - `AiChatReference` 已扩展可承载 retrieval 来源字段：`referenceType / sourcePath / docId / chunkIndex / content`
- 2026-03-25：本轮 Java 定向验证结果：
  - 由于机器未预装 Maven，临时下载 `apache-maven-3.9.9` 到 `%TEMP%` 执行验证
  - `mvn -Dtest=AiRetrievalClientImplTest,AiChatServiceRetrievalTest,OpenAiCompatibleProviderTest test` -> `6 passed`
  - `mvn -Dtest=AiRetrievalPropertiesTest,AiRetrievalClientImplTest,AiChatServiceRetrievalTest,OpenAiCompatibleProviderTest test` -> `7 passed`
- 2026-03-25：完成第二阶段端到端运行态联调（本地 fake-embedder smoke）：
  - 由于仓库中没有可直接使用的 Python retrieval 运行态 settings 文件/embedding key，且宿主机 `9001` 端口被其他进程占用，未直接使用真实 Google embedding settings
  - 使用项目内 `create_app()` + `run_ingest()` 临时拉起 fake-embedder 版 Python retrieval API：`127.0.0.1:9002`
  - 使用当前源码重新打包并重建 `ruoyiproject-ruoyi-server` 镜像：
    - `mvn -DskipTests package` -> `BUILD SUCCESS`
    - `docker build -t ruoyiproject-ruoyi-server RuoYi-Vue-fast` -> 成功
  - 运行临时 Java 容器做运行态覆盖，不改仓库默认配置：
    - `JAVA_TOOL_OPTIONS=-Dretrieval.enabled=true -Dretrieval.base-url=http://host.docker.internal:9002 -Dretrieval.top-k=3`
    - 临时容器端口：`18080 -> 8080`
  - 成功链路验证：
    - `POST /ai/chat/send` with `question=\"Where is probe XYZ?\"`
    - 返回 `answer=\"检索探针 XYZ 位于“系统管理 > 用户管理 > 列表页”。\"`
    - 返回 `references` 中包含 2 条 `referenceType=retrieval` 记录，字段含 `sourcePath / docId / chunkIndex / content`
  - 失败降级链路验证：
    - 停止 `127.0.0.1:9002` 的 Python retrieval API 后再次发送相同问题
    - Java 返回 `200`，`fallback=false`，`references=[]`
    - 容器日志出现：`Retrieval degraded to pure chat: 调用 retrieval 服务失败: Connection refused`
- 2026-03-25：当前第二阶段剩余风险/备注：
  - 真实 Google embedding settings 的 Python retrieval 运行态联调仍缺少本地 settings 文件或 embedding key
  - 但 Java retrieval 集成、成功链路、失败降级链路已通过真实 HTTP 调用完成 smoke 级联调

## 当前结论
- 路径三第一阶段已基本完成。
- **路径三第二阶段已全部完成**（Task 1–7 全部 `[x]`）：
  - Python retrieval API 已落地
  - Java retrieval 配置与 DTO 已落地
  - Java retrieval client、聊天链路接入与 provider 上下文扩展已落地
  - 端到端成功链路与失败降级链路已完成 smoke 级联调
  - 文档同步已完成：`Execution-Plan-Path3-Phase2.md`、`task.md`、`Implement.md`、`api-contract.md`、`status-snapshot.md`
- 下一优先级：生产化加固（次优先级清单见 `task.md`）。

## 路径三第二阶段 Task 7 文档同步记录
- 2026-03-25：完成 `Execution-Plan-Path3-Phase2.md` 所有 Task 1–7 checkbox 更新为 `[x]`。
- 2026-03-25：更新 `status-snapshot.md`，第二阶段标记为已完成，下一步为生产化加固。
- 2026-03-25：更新 `Documentation.md`（本文件），补齐 Task 7 文档同步记录。

## 真实 Google Embedding 运行态联调记录
- 2026-03-25：完成真实 Google embedding 运行态联调。
  - 创建 `config/settings.yaml`（已加入 `.gitignore`）：
    - `base_url=https://generativelanguage.googleapis.com/v1beta/openai/`
    - `model=gemini-embedding-001`
  - 真实 ingest 结果：`4 documents -> 11 chunks`，manifest 写入 `output/index_manifest.json`
  - 启动 Python retrieval API（port 9002，因 9001 被占用）
  - 验证查询 `{"query":"如何管理用户","top_k":3}`：
    - HTTP `200`，返回 3 条结果：
      - Top-1 (score 0.753): `sample-faq.txt` — "如何找到用户管理？进入系统管理，再点击用户管理。"
      - Top-2 (score 0.717): `sample-guide.md` — "用户管理入口位于系统管理菜单下"
      - Top-3 (score 0.646): `ruoyi_business_knowledge.md` — User Management 详细信息
  - 结论：真实 Google embedding 检索语义匹配准确，来源追踪完整，第二阶段真实运行态联调补做完成。
