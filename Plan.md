# Ruoyi AI Agent 计划

## 唯一事实来源
- `Plan.md` 是当前实施阶段的唯一事实来源。
- 如果实现与本文冲突，先更新本文，再修改代码。
- `Documentation.md` 记录真实执行结果。
- `task.md` 记录任务状态。
- `Implement.md` 记录执行纪律和验证规则。

## 当前基线
- AI 客服一期已交付并完成运行态验证。
- 导航型教程助手一期已交付并完成运行态验证。
- 路径三第一阶段已基本跑通：
  - 已完成 `python-langchain-pipeline`
  - 已完成 `loader / splitter / embedder / store / query_demo`
  - 已验证 `md / txt / pdf -> embedding -> Chroma -> top-k query`
  - 已通过真实 Google AI Studio OpenAI 兼容 embedding 验证
  - 当前自动化测试结果为 `python -m pytest tests -v -> 9 passed`

## 路径三第一阶段结论

### 目标
- 在不改 Java 在线聊天主链路的前提下，先证明 `Python + LangChain + Chroma` 的离线知识构建能力成立。

### 范围
- 做：
  - 读取 `knowledge-docs/`
  - 支持 `md / txt / pdf`
  - 切片
  - embedding
  - 写入 Chroma
  - query demo 返回 top-k
- 不做：
  - 不接 Java 在线链路
  - 不改 `AiChatServiceImpl`
  - 不做 Python 微服务化
  - 不做 Docker 编排

### 固定约定
- 目录：
  - `ruoyi-aiagent/python-langchain-pipeline/`
  - `ruoyi-aiagent/knowledge-docs/`
- 模块：
  - `loader`
  - `splitter`
  - `embedder`
  - `store`
  - `query_demo`
- metadata：
  - `doc_id`
  - `source_path`
  - `file_type`
  - `chunk_index`
  - `title`
  - `updated_at`
- 切片策略：
  - `chunk_size=500~800`
  - `chunk_overlap=80~120`
- 向量库：
  - `Chroma`
- ingest 策略：
  - 第一版只做全量重建
  - 结构上预留后续增量更新
- 索引状态文件：
  - `output/index_manifest.json`

### 依赖约束
- embedding 默认走 OpenAI 兼容接口。
- 当前真实可用的 provider 方案为：
  - `baseUrl=https://generativelanguage.googleapis.com/v1beta/openai/`
  - `model=gemini-embedding-001`
- 第一阶段默认不引入 `LiteLLM`。
- 如果后续必须引入 `LiteLLM`：
  - 必须显式避开 `1.82.7`、`1.82.8`
  - 必须精确 pin 安全版本

## 路径三第二阶段：Python 检索 API + Java 调用

### 目标
- 把第一阶段已经跑通的检索能力服务化为一个很薄的 Python REST API。
- 保持 Java 仍然掌握主聊天链路。
- 第二阶段只做检索增强，不让 Python 直接生成最终答案。

### 边界
- 做：
  - 在 `python-langchain-pipeline` 中新增本地 REST 检索服务
  - 暴露 `POST /api/retrieval/search`
  - Java 通过 REST 调用 Python 检索服务
  - Java 在检索失败时自动降级回原有纯 chat 链路
- 不做：
  - Python 直接生成最终答案
  - 增量索引更新
  - ACL / Hybrid Search / Rerank / 安全网关
  - Docker 编排

### 推荐架构
- Python：
  - 复用第一阶段已有 `embedder` 与 `store`
  - 启动时加载配置、embedder、Chroma store
  - 请求时只执行 query embedding 和 similarity search
- Java：
  - 新增一个很薄的 retrieval client
  - 在 `AiChatServiceImpl` 中按配置决定是否调用检索
  - 检索命中后由 Java 组装 context
  - 最终答案仍由现有 chat provider 生成

### REST 契约
- `POST /api/retrieval/search`
- 请求体：
  - `query`
  - `top_k` 可选
- 响应体：
  - `query`
  - `results[]`
  - 每条结果至少包含：
    - `content`
    - `source_path`
    - `chunk_index`
    - `score`
    - `title`
    - `doc_id`

### 配置约定
- Python：
  - `api.enabled`
  - `api.host`
  - `api.port`
  - `top_k`
  - 继续复用：
    - `chroma_persist_dir`
    - `embedding.base_url`
    - `embedding.api_key`
    - `embedding.model`
- Java：
  - `retrieval.enabled`
  - `retrieval.baseUrl`
  - `retrieval.timeoutMs`
  - `retrieval.topK`

### 验收标准
- Python 检索服务能启动并连接已有 Chroma 索引。
- 直接调用 REST API 能返回 top-k 结果。
- Java 能成功调用 Python 检索 API。
- Python 检索服务失败时，Java 能自动降级回原有纯 chat。
- 能完成一次端到端联调并看到“检索结果参与回答”。

### 实施顺序
1. 先实现 Python 本地 retrieval API。
2. 再实现 Java retrieval client 与配置开关。
3. 最后验证“检索成功”和“检索失败降级”两条链路。

## 次优先级：生产化加固
- AI 安全网关
- Prompt Injection 检测
- PII 脱敏
- ACL
- Hybrid Search
- Rerank
- 强制拒答
- provider 限流、预算、trace
