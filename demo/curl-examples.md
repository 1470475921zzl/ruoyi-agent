# 演示命令

## 约定
- 容器内默认后端地址：`http://localhost:8080`
- 本地联调地址：`http://127.0.0.1:18080`
- 下面统一用 `$BASE` 表示后端地址

```powershell
$BASE = "http://127.0.0.1:18080"
```

## 1. 登录获取 Token
```powershell
curl -X POST "$BASE/login" `
  -H "Content-Type: application/json" `
  -d "{\"username\":\"admin\",\"password\":\"admin123\"}"
```

## 2. 查询 AI 配置
```powershell
curl -H "Authorization: Bearer {token}" "$BASE/ai/config"
```

## 3. 保存 AI 配置
```powershell
curl -X PUT "$BASE/ai/config" `
  -H "Authorization: Bearer {token}" `
  -H "Content-Type: application/json" `
  -d "{\"baseUrl\":\"https://example.com/v1\",\"apiKey\":\"sk-demo\",\"model\":\"gpt-4o-mini\",\"temperature\":0.2,\"maxTokens\":800,\"systemPrompt\":\"你是 Ruoyi 后台客服助手。\",\"fallbackReply\":\"暂时没有找到准确答案，请联系管理员。\"}"
```

## 4. 新增 FAQ
```powershell
curl -X POST "$BASE/ai/knowledge" `
  -H "Authorization: Bearer {token}" `
  -H "Content-Type: application/json" `
  -d "{\"title\":\"账号锁定处理\",\"category\":\"账号\",\"question\":\"账号被锁怎么办\",\"answer\":\"请联系管理员解锁或等待系统自动解锁。\",\"keywords\":\"账号,锁定,解锁\",\"status\":\"0\",\"priority\":10,\"remark\":\"客服常见问题\"}"
```

## 5. 查询 FAQ 列表
```powershell
curl -H "Authorization: Bearer {token}" "$BASE/ai/knowledge/list?pageNum=1&pageSize=10"
```

## 6. 查询单条 FAQ
```powershell
curl -H "Authorization: Bearer {token}" "$BASE/ai/knowledge/1"
```

## 7. 新建会话
```powershell
curl -X POST "$BASE/ai/chat/session" `
  -H "Authorization: Bearer {token}" `
  -H "Content-Type: application/json" `
  -d "{\"title\":\"测试会话\"}"
```

## 8. 查询会话列表
```powershell
curl -H "Authorization: Bearer {token}" "$BASE/ai/chat/session/list?pageNum=1&pageSize=10"
```

## 9. 查询会话详情
```powershell
curl -H "Authorization: Bearer {token}" "$BASE/ai/chat/session/1"
```

## 10. 发送命中 FAQ 的问题
```powershell
curl -X POST "$BASE/ai/chat/send" `
  -H "Authorization: Bearer {token}" `
  -H "Content-Type: application/json" `
  -d "{\"sessionId\":1,\"question\":\"账号被锁怎么办\"}"
```

## 11. 发送兜底问题
```powershell
curl -X POST "$BASE/ai/chat/send" `
  -H "Authorization: Bearer {token}" `
  -H "Content-Type: application/json" `
  -d "{\"sessionId\":1,\"question\":\"unrelated issue 12345\"}"
```
