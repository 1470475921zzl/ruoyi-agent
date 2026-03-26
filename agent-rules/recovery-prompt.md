# AI Agent 新窗口恢复记忆 Prompt

> 每次新开 Coding Agent 窗口时，把下面分隔线内的内容完整粘贴为首条消息。

---

先读取以下快照文件恢复上下文，必须先读：

`D:\Desktop\ruoyiproject\ruoyi-aiagent\agent-rules\status-snapshot.md`

当前恢复目标：
- 先确认项目当前阶段是否仍然是“路径三第二阶段检索服务接入”
- 先确认第一阶段是否仍然保持“已基本跑通”
- 先确认第二阶段固定路线是否仍然是：
  - Python 提供本地 REST 检索服务
  - Java 通过 REST 调用 Python
  - Python 只做检索，不直接生成最终答案

以下文件只在需要时按需读取，不要一次性全读：
- `D:\Desktop\ruoyiproject\ruoyi-aiagent\Plan.md`
  - 需要确认当前阶段目标、边界、设计决策时读取
- `D:\Desktop\ruoyiproject\ruoyi-aiagent\Implement.md`
  - 需要确认执行规则、验证纪律时读取
- `D:\Desktop\ruoyiproject\ruoyi-aiagent\task.md`
  - 需要确认任务完成状态时读取
- `D:\Desktop\ruoyiproject\ruoyi-aiagent\Documentation.md`
  - 需要查看历史排查、运行态验证和踩坑记录时读取
- `D:\Desktop\ruoyiproject\ruoyi-aiagent\contracts\api-contract.md`
  - 需要确认现有聊天接口或第二阶段 Python 检索接口契约时读取
- `D:\Desktop\ruoyiproject\ruoyi-aiagent\Execution-Plan-Path3-Phase2.md`
  - 需要按计划开始第二阶段实现时读取

读取快照后，先输出：
- 你恢复出的当前项目状态，简要即可
- 当前未完成事项
- 你准备执行的第一步

如果你发现快照内容与代码或文档实查不一致，以代码和当前文档实查结果为准，并立即修正文档。

执行过程中，只要发生以下任一情况，就必须自动回写文档，而不是拖到最后统一补：
- 完成代码改动
- 完成 SQL 导入或数据库变更
- 完成 Docker 重建或运行态修复
- 完成接口联调、测试、构建验证
- 完成关键根因定位或结论确认

自动回写规则：
- 默认至少更新：
  - `D:\Desktop\ruoyiproject\ruoyi-aiagent\Documentation.md`
  - `D:\Desktop\ruoyiproject\ruoyi-aiagent\agent-rules\status-snapshot.md`
- 如果任务状态变化，更新：
  - `D:\Desktop\ruoyiproject\ruoyi-aiagent\task.md`
- 如果执行规则变化，更新：
  - `D:\Desktop\ruoyiproject\ruoyi-aiagent\Implement.md`
- 如果接口字段或语义变化，更新：
  - `D:\Desktop\ruoyiproject\ruoyi-aiagent\contracts\api-contract.md`
- 如果设计决策变化，先更新：
  - `D:\Desktop\ruoyiproject\ruoyi-aiagent\Plan.md`

收工前必须再次检查上述文档是否已同步，尤其是：

`D:\Desktop\ruoyiproject\ruoyi-aiagent\agent-rules\status-snapshot.md`
