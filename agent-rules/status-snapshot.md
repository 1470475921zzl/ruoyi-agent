# 项目状态快照
> 本文件是 Agent 新窗口恢复记忆的唯一必读文件，控制在 50 行内。
> 每次真实执行后自动更新；收工前必须检查是否已同步。

## 1. 当前状态
- AI 客服一期已交付并验证完成。
- 导航型教程助手一期已交付并验证完成。
- 路径三第一阶段已基本跑通：
  - `python-langchain-pipeline` 已落地
  - `loader / splitter / embedder / store / query_demo` 已完成
  - 已验证 `md / txt / pdf -> embedding -> Chroma -> query top-k`
  - Google AI Studio 官方 OpenAI 兼容 embedding 已验证通过
  - 自动化测试结果为 `python -m pytest tests -v -> 9 passed`
- **路径三第二阶段已完成**（Task 1–7 全部 `[x]`）。
- **项目总结与差距分析已落盘**：见 `agent-information/` 目录。

## 2. 第一阶段关键结论
- 当前可用 embedding 入口：
  - `baseUrl=https://generativelanguage.googleapis.com/v1beta/openai/`
  - `model=gemini-embedding-001`
- `gemini-embedding-1` 不是当前有效模型名。
- `http://127.0.0.1:8317/v1` 可用于 chat，但不可用于 `/v1/embeddings`。
- 第一阶段默认不引入 `LiteLLM`；若后续必须引入，必须避开 `1.82.7`、`1.82.8`。

## 3. 当前真实优先级
- 路径三第二阶段"检索服务接入"已全部完成。
- 下一优先级为"生产化加固"（次优先级清单见 `task.md`）。

## 4. 第二阶段固定定义（已完成）
- Python 提供本地 REST 检索服务。
- Java 通过 REST 调用 Python。
- Python 只做检索，不直接生成最终答案。
- Java 负责上下文组装和最终回答生成。
- 默认接口：
  - `POST /api/retrieval/search`
  - 返回 `content / source_path / chunk_index / score / title / doc_id`

## 5. 第二阶段不做
- 不做 Python 直接回答
- 不做增量索引更新
- 不做 ACL / Hybrid Search / Rerank / 安全网关
- 不做 Docker 编排

## 6. 第二阶段完成摘要
- Python retrieval API 已落地（`14 passed`）。
- Java retrieval 全链路已落地（`7 passed`）。
- 端到端 smoke 联调已通过：成功链路 + 失败降级链路。
- `Execution-Plan-Path3-Phase2.md` 所有 checkbox 已 `[x]`。
- **真实 Google embedding 运行态联调已通过**：
  - 4 documents → 11 chunks，`gemini-embedding-001`
  - `POST /api/retrieval/search` 返回语义准确的 top-k 结果
  - API key 已本地化至 `config/settings.yaml`（已 `.gitignore`）

## 7. 下一步优先级
- 次优先级：生产化加固（安全网关、Prompt Injection 检测、PII 脱敏、ACL 等）。
