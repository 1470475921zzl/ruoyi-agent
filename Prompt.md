# Ruoyi AI 客服一期规格

## 目标
- 在 Ruoyi 后台内新增一个登录后可用的 AI 客服工作台。
- 支持基于后台维护 FAQ 的智能问答。
- 保存聊天会话和消息留痕，便于人工追踪和后续优化。
- 通过 OpenAI 兼容接口接入模型，支持配置 `baseUrl`、`apiKey`、`model`。

## 非目标
- 不做对外访客客服入口。
- 不做文档上传切片、向量库、联网搜索。
- 不做 SSE/流式输出。
- 不做自动执行后台业务动作。
- 不做自动转人工工单。

## 硬性约束
- 必须遵循 Ruoyi 现有后端分层和前端 CRUD 风格。
- 所有任务文档和本期设计产物统一放在 `ruoyi-aiagent/`。
- 每次实际执行后都必须自动回写相关文档，不等待人工提醒。
- 前端只通过既有鉴权机制访问，未登录用户不可用。
- `apiKey` 不允许明文回显到前端。
- 无知识命中时必须返回兜底回复，不能编造答案。
- AI 请求失败时不能导致接口 500 崩溃，必须返回受控错误或兜底结果并保留留痕。
- 默认请求采用同步 HTTP 响应；前端聊天接口可单独放宽超时时间。

## 交付物
- `ruoyi-aiagent/Prompt.md`
- `ruoyi-aiagent/Plan.md`
- `ruoyi-aiagent/Implement.md`
- `ruoyi-aiagent/Documentation.md`
- `ruoyi-aiagent/sql/ruoyi_aiagent.sql`
- `ruoyi-aiagent/sql/menu_seed.sql`
- `ruoyi-aiagent/contracts/api-contract.md`
- `ruoyi-aiagent/demo/curl-examples.md`
- 后端 `project.ai` 模块代码
- 前端 AI 工作台、知识库管理、模型配置页面

## Done when
- 文档、SQL、接口契约齐备且内容一致。
- 后端提供 FAQ CRUD、配置读取保存、会话列表、会话详情、发送问题接口。
- 前端可以完成“配置模型 -> 维护 FAQ -> 发起提问 -> 查看历史”整条链路。
- 后端 `mvn test`、`mvn -DskipTests package` 通过。
- 前端 `npm run build:prod` 通过。
- `Documentation.md` 中记录实际运行命令、当前状态、已知问题和后续项。
- `Implement.md`、`task.md`、`agent-rules/status-snapshot.md` 与当前实际进度保持同步。
