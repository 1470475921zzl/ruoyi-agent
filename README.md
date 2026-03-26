# RuoYi AI Agent

基于 RuoYi 后台体系扩展的一套 AI Agent / AI 客服方案，当前仓库主要沉淀了 AI 模块设计文档、接口约定、SQL 初始化脚本，以及离线知识入库与本地检索 API 的 Python Pipeline。

## 项目目标

- 为 RuoYi 后台提供登录后可用的 AI 工作台
- 支持 FAQ 命中、知识库检索增强、纯模型回答和失败降级
- 支持基于 OpenAI 兼容接口的模型配置
- 保留会话、引用来源和检索结果，方便追踪与优化

## 当前架构

- Java / Spring Boot：承载 RuoYi 后台业务、会话管理、权限控制、模型编排
- Python / LangChain / FastAPI：承载离线知识入库、向量化、Chroma 检索、本地 Retrieval API
- 模型接口：当前文档与样例以 Google AI Studio OpenAI 兼容入口为例

整体链路可概括为：

1. 用户在 RuoYi 后台发起问题
2. Java 侧优先走 FAQ / 页面导航 / Retrieval 聚合
3. Python 侧返回检索片段与来源
4. Java 侧拼装上下文并调用大模型生成答案
5. 当检索或模型调用失败时，自动降级到纯聊天或兜底回复

## 仓库内容

- `python-langchain-pipeline/`：离线入库、向量检索、本地 Retrieval API
- `knowledge-docs/`：示例知识文档
- `sql/`：AI 配置与菜单初始化脚本
- `contracts/`：接口契约
- `demo/`：调用示例
- `agent-information/`：项目背景与上下文摘要
- `agent-rules/`：阶段状态和恢复提示
- `Plan.md` / `Implement.md` / `Documentation.md`：方案、执行记录和验证沉淀

## 核心能力

- 多层问答链路：导航、FAQ、RAG、纯模型、兜底降级
- 本地知识库：支持 `md`、`txt`、`pdf`
- 向量存储：Chroma 本地持久化
- 检索接口：`POST /api/retrieval/search`
- 引用追踪：返回 `sourcePath`、`docId`、`chunkIndex` 等来源信息

## 快速开始

### 1. Python Retrieval Pipeline

进入目录：

```powershell
cd python-langchain-pipeline
```

安装依赖：

```powershell
python -m pip install -e .
```

复制本地配置：

```powershell
Copy-Item config/settings.example.yaml config/settings.yaml
```

填写你自己的运行配置，重点包括：

- `knowledge_docs_dir`
- `chroma_persist_dir`
- `embedding.base_url`
- `embedding.api_key`
- `embedding.model`

执行离线入库：

```powershell
python -m app.ingest --settings config/settings.yaml
```

启动本地检索 API：

```powershell
.\scripts\run_api.ps1 -Settings config/settings.yaml -Host 127.0.0.1 -Port 9001
```

### 2. Java / RuoYi 侧接入

本仓库包含若依 AI 模块接入所需的设计与脚本，但不包含完整 RuoYi 基座代码。接入时重点参考：

- [`sql/ruoyi_aiagent.sql`](sql/ruoyi_aiagent.sql)
- [`sql/menu_seed.sql`](sql/menu_seed.sql)
- [`contracts/api-contract.md`](contracts/api-contract.md)
- [`demo/curl-examples.md`](demo/curl-examples.md)

## 配置与密钥安全

- 真实密钥不要写入仓库
- `python-langchain-pipeline/config/settings.yaml` 仅用于本地运行，已被忽略
- 仓库只保留 `settings.example.yaml` 作为示例
- Java 侧建议通过 `sys_config` 或部署环境注入 `apiKey`
- 接口对外只返回密钥状态或掩码信息，不回显明文

如果密钥曾经进入 Git 历史，应立即轮换。

## 参考文档

- [`Documentation.md`](Documentation.md)
- [`Plan.md`](Plan.md)
- [`Implement.md`](Implement.md)
- [`Prompt.md`](Prompt.md)

## 当前状态

当前公开仓库重点可复用部分是：

- Python 检索 Pipeline
- 文档、契约和 SQL 脚本
- RuoYi AI 模块的实现思路与接入边界

如果你要把它继续演进成可直接运行的完整项目，下一步通常是把对应的 RuoYi Java 模块和前端页面代码一并整理进同一仓库。
