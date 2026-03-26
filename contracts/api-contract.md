# AI 模块接口契约

## RuoYi 后端接口

### `GET /ai/knowledge/list`
- 查询参数：
  - `pageNum`
  - `pageSize`
  - `title`
  - `category`
  - `status`
- 返回：
  - RuoYi 标准分页结构 `rows + total`

### `GET /ai/knowledge/{knowledgeId}`
- 返回单条 FAQ。

### `POST /ai/knowledge`
- 请求体：
```json
{
  "title": "账号锁定处理",
  "category": "账号",
  "question": "账号被锁怎么办？",
  "answer": "请联系管理员解锁或等待系统自动解锁。",
  "keywords": "账号,锁定,解锁",
  "status": "0",
  "priority": 10,
  "remark": "客服常见问题"
}
```

### `PUT /ai/knowledge`
- 请求体与新增一致，但包含 `knowledgeId`。

### `DELETE /ai/knowledge/{knowledgeIds}`
- 批量删除 FAQ。

### `GET /ai/config`
- 返回当前 AI 模型配置，包含 `baseUrl`、`model`、`temperature`、`maxTokens`、`systemPrompt`、`fallbackReply`、`apiKeyConfigured`、`apiKeyMasked`。

### `PUT /ai/config`
- 约束：
  - `apiKey` 传空字符串时，不覆盖已有配置。

### `GET /ai/chat/session/list`
- 返回会话分页列表。

### `POST /ai/chat/session`
- 新建会话。

### `GET /ai/chat/session/{sessionId}`
- 返回会话与消息详情。

### `POST /ai/chat/send`
- 请求体：
```json
{
  "sessionId": 1,
  "question": "账号被锁怎么办？"
}
```
- 响应体保持当前前端兼容结构：
  - `sessionId`
  - `answer`
  - `references`
    - FAQ 引用保持现有字段：`knowledgeId / title / category / score`
    - 第二阶段接入后，`references` 也可携带 retrieval 引用：
      - 通用字段：`referenceType / title / category / score`
      - retrieval 扩展字段：`sourcePath / docId / chunkIndex / content`
  - `matched`
  - `confidence`
  - `latencyMs`
  - `usage`
  - `fallback`

## 路径三第二阶段：Python 检索服务契约

### `POST /api/retrieval/search`
- 说明：
  - 该接口由本地 Python 检索服务提供，不属于当前 RuoYi Java Controller。
  - Java 第二阶段通过 REST 调用该接口获取 top-k 检索结果。

- 请求体：
```json
{
  "query": "用户管理在哪里",
  "top_k": 5
}
```

- 响应体：
```json
{
  "query": "用户管理在哪里",
  "results": [
    {
      "content": "系统管理下包含用户管理菜单。",
      "source_path": "sample-guide.md",
      "chunk_index": 0,
      "score": 0.91,
      "title": "示例指南",
      "doc_id": "knowledge-docs/sample-guide.md"
    }
  ]
}
```

- 错误语义：
  - `400`：`query` 为空或请求体不合法
  - `502`：embedding provider 调用失败
  - `503`：Chroma 索引未准备好或服务依赖未初始化
  - `500`：未预期的服务内部异常
