# Ruoyi AI Agent 任务清单

## 已完成：AI 客服一期
- [x] 建立 `ruoyi-aiagent/` 文档体系
- [x] 完成 AI 后端基础结构、FAQ、provider、fallback 主链路
- [x] 完成 AI 聊天、知识库、模型配置前端页面
- [x] 完成后端测试、打包与前端构建
- [x] 完成真实模型网关联调

## 已完成：导航型教程助手一期
- [x] 冻结设计并落盘
- [x] 完成表结构、mapper、service、scorer、resolver
- [x] 接入聊天主流程中的导航优先链路
- [x] 完成 SQL 导入与运行态验证

## 已完成：路径三第一阶段
- [x] 规划并创建 `python-langchain-pipeline/`
- [x] 规划并创建 `knowledge-docs/`
- [x] 支持 `md / txt / pdf`
- [x] 完成 `loader / splitter / embedder / store / query_demo`
- [x] 写入 `output/index_manifest.json`
- [x] 完成本地测试与 FakeEmbedder 闭环验证
- [x] 完成真实 OpenAI 兼容 embedding 运行态验证
- [x] 确认可用 provider 为 Google AI Studio 官方 OpenAI 兼容接口

## 当前待办：路径三第二阶段检索服务接入
- [x] 冻结路线：Python 提供检索 API，Java 通过 REST 调用
- [x] 冻结边界：Python 只做检索，不直接生成最终答案
- [x] 冻结接口形态：薄 REST 服务，默认 `POST /api/retrieval/search`
- [x] 把第二阶段设计写入 `Plan.md`
- [x] 输出第二阶段实施计划：`Execution-Plan-Path3-Phase2.md`
- [x] 在 `python-langchain-pipeline` 中新增本地 retrieval API
- [x] 为 Python 检索服务补齐配置、脚本与测试
- [x] 在 Java 侧新增 retrieval 配置与 DTO
- [x] 在 Java 侧新增 REST client
- [x] 在 `AiChatServiceImpl` 中接入“可选检索增强 + 失败降级”
- [x] 完成一次 Python + Java 端到端联调
- [x] 把第二阶段真实结果回写文档

## 次优先级：生产化加固
- [ ] AI 安全网关
- [ ] Prompt Injection 检测
- [ ] PII 脱敏
- [ ] ACL
- [ ] Hybrid Search
- [ ] Rerank
- [ ] 强制拒答
- [ ] provider 限流、预算、trace
