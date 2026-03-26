# Ruoyi AI Agent 执行说明

## 基本规则
- `Plan.md` 是唯一事实来源。
- 若实现与文档冲突，先改文档，再改代码。
- 不顺手扩范围，只处理当前阶段目标。
- 真实执行结果、坑点、验证结论必须回写 `Documentation.md`。
- 收工前必须更新 `agent-rules/status-snapshot.md`。

## 当前阶段
- 当前执行阶段已切换到“路径三第二阶段检索服务接入”。
- 第一阶段已完成：
  - 离线 ingest pipeline 已跑通
  - Chroma 已能写入与查询
  - Google AI Studio 官方 OpenAI 兼容 embedding 已验证
  - 自动化测试为 `9 passed`

## 第二阶段只做
- Python 本地 REST 检索服务
- Java REST 调用 Python
- Java 组装检索上下文并继续调用现有 chat provider
- 检索失败时 Java 自动降级回原有纯 chat

## 第二阶段不做
- Python 直接生成最终答案
- 增量索引更新
- ACL / Hybrid Search / Rerank / 安全网关
- Docker 编排

## 文档同步规则
- 第二阶段每次真实执行后，至少同步：
  - `ruoyi-aiagent/Plan.md`
  - `ruoyi-aiagent/Documentation.md`
  - `ruoyi-aiagent/task.md`
  - `ruoyi-aiagent/contracts/api-contract.md`
  - `ruoyi-aiagent/agent-rules/status-snapshot.md`
- 如果执行规则或阶段边界变化，还要同步：
  - `ruoyi-aiagent/Implement.md`

## 验证纪律
- Python 侧至少执行 API 相关 pytest。
- Java 侧至少执行 retrieval client 与聊天链路的定向测试。
- 联调时必须验证两条链路：
  - 检索成功
  - 检索失败自动降级
- 验证失败时，不得宣称第二阶段完成。

## 已确认约束
- 第一阶段和第二阶段默认不引入 `LiteLLM`。
- 如果后续必须引入 `LiteLLM`：
  - 必须避开 `1.82.7`
  - 必须避开 `1.82.8`
  - 必须精确 pin 安全版本
- 当前真实可用的 embedding provider 为：
  - `baseUrl=https://generativelanguage.googleapis.com/v1beta/openai/`
  - `model=gemini-embedding-001`
