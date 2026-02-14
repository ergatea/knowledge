# 如何使用 OpenClaw Scheduler？

## 回答

OpenClaw Gateway 支持 Cron 定时任务功能：

### 添加定时任务

```bash
# 通过 CLI 添加
openclaw scheduler add \
  --name "knowledge-sync" \
  --cron "0 0 * * *" \
  --schedule "daily" \
  --command "cd /home/tang/.openclaw/workspace/knowledge/tools && bash sync-knowledge.sh"

# 查看所有定时任务
openclaw scheduler list

# 删除任务
openclaw scheduler remove <task-id>
```

### Cron 语法

```
0 0 * * *  # 每天 UTC 00:00 (北京时间 08:00)
0 */6 * * *  # 每 6 小时
0 */1 * * *  # 每小时
```

### 日志查看

定时任务的日志保存在：
```bash
cat /home/tang/.openclaw/workspace/knowledge/logs/sync-YYYYMMDD.log
```

---

## 元数据

- **日期**: 2026-02-13 15:50
- **Session**: 自动生成
- **分类**: 技术, 项目相关

---
