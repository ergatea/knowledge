# Knowledge 自动化工具

本目录包含 Tang's AI Assistant 知识库的自动化工具。

---

## 工具列表

| 工具 | 功能 | 状态 |
|------|------|------|
| `sync-knowledge.sh` | 每日自动同步 Q&A、Insights、Concepts | ✅ |
| `auto-extract-v3.py` | 从 session 中提取 Q&A | ✅ |
| `auto-insights.py` | 从 Q&A 中提炼洞察 | ✅ |
| `auto-concepts.py` | 从 Q&A 中沉淀概念 | ✅ |
| `build-graph.py` | 建立概念关联和图谱 | ✅ |

---

## 使用方法

### 手动同步

```bash
cd /home/tang/.openclaw/workspace/knowledge/tools
bash sync-knowledge.sh
```

### 定时同步

使用 OpenClaw Scheduler 或 GitHub Actions 每日自动同步。

参考：`../docs/OPENCLAW_SCHEDULER.md`

---

## 工作流程

```
对话历史 (sessions/)
   ↓ 提取
auto-extract-v3.py
   ↓ 生成
qna/ (Q&A 文件）
   ↓ 识别
auto-insights.py
   ↓ 生成
insights/ (Insights 文件）
   ↓ 提炼
auto-concepts.py
   ↓ 生成
concepts/ (Concepts 文件）
   ↓ 关联
build-graph.py
   ↓ 生成
concept-relations.md, knowledge-graph.mmd
```

---

## 日志

所有工具的日志保存在：
`../logs/sync-YYYYMMDD.log`

---

*Created: 2026-02-13 15:35*
