# Knowledge 知识库

**最后更新**: 2026-02-13 15:25

---

## 📚 知识库说明

这是 Tang 的 AI Assistant 知识库，包含：
- **131 Q&A** - 从对话历史中提取
- **3 Insights** - 技术偏好、决策模式、项目管理
- **6 Concepts** - 核心概念体系
- **8 Relations** - 概念间关联
- **1 Mermaid Graph** - 知识图谱可视化
- **1 HTML Interface** - Web 界面

---

## 📊 知识库统计

| 类型 | 数量 | 说明 |
|------|------|------|
| Q&A | 131 | 从 57 个 session 中提取 |
| Insights | 3 | GLM微调、技术偏好、决策模式 |
| Concepts | 6 | 三条腿、十六字心传、验证优先、断点续传、无为而治、盗机哲学 |
| Relations | 8 | 概念间关联关系 |
| Graph | 1 | Mermaid 可视化图谱 |
| Interface | 1 | HTML Web 界面 |
| **总计** | **151** | 完整知识体系 |

---

## 📂 目录结构

```
knowledge/
├── qna/                           # Q&A - 131 条
│   ├── 项目相关/
│   ├── 技术问题/
│   ├── 哲学思考/
│   ├── 投资相关/
│   └── 其他/
├── insights/                       # 洞察 - 3 条
│   ├── 20260213-insight-GLM微调-数据质量---数量.md
│   ├── 20260213-insight-Tang-的技术偏好与实践方式.md
│   └── 20260213-insight-决策模式-先验证后扩展.md
├── concepts/                      # 概念 - 6 条
│   ├── 三条腿.md
│   ├── 十六字心传.md
│   ├── 先验证可行性再扩展.md
│   ├── 断点续传.md
│   ├── 无为而治.md
│   └── 盗机哲学.md
├── concept-relations.md           # 关联 - 8 个
├── knowledge-graph.mmd           # 图谱 - 1 个
├── knowledge-graph.html           # Web 界面 - 1 个
├── tools/                          # 自动化工具
│   ├── auto-extract-v3.py
│   ├── auto-insights.py
│   ├── auto-concepts.py
│   ├── build-graph.py
│   └── sync-knowledge.sh
├── docs/                          # 文档
│   └── OPENCLAW_SCHEDULER.md
└── README.md                        # 本文件
```

---

## 🎯 核心概念体系

### 哲学/世界观层

**三条腿** (Grassroots 哲学)
- 实践 > 理论
- 成本意识
- 本地 + 云端混合

**十六字心传** (圆觉三观)
- 直面现实
- 批判性思维
- 创造性构建
- 系统性执行
- 开放性学习
- 平衡性统筹
- 持续性迭代

### 方法论层

**先验证可行性再扩展** (决策原则)
- PoC 验证 > 大规模投入
- 降低风险
- 避免浪费

### 实践/技术层

**断点续传** (技术原则)
- 长时间任务支持中断恢复
- 避免重复工作
- 节省 API 成本

**无为而治** (管理哲学)
- 通过设计良好系统让流程自动化
- Cron 自动运行
- GitHub Actions 自动化

**盗机哲学** (哲学思考)
- 把握时机
- 避免被消耗
- 获取资源

---

## 🔄 知识流转

```
对话历史 (57 sessions)
   ↓ 自动提取
knowledge/qna/ (131 条)
   ↓ 模式识别
knowledge/insights/ (3 条)
   ↓ 概念沉淀
knowledge/concepts/ (6 条)
   ↓ 关联分析
knowledge/concept-relations.md (8 个)
   ↓ 可视化
knowledge/knowledge-graph.mmd (Mermaid)
   ↓ Web 界面
knowledge/knowledge-graph.html
   ↓ 复用
GLM/Investing/Grassroots/Reading
```

---

## 🚀 使用指南

### 查找 Q&A
```bash
# 按分类查找
find knowledge/qna/技术问题 -name "*.md"
find knowledge/qna/项目相关 -name "*.md"

# 按关键词查找
find knowledge/qna -name "*GLM*"
find knowledge/qna -name "*API*"
```

### 查找洞察
```bash
ls knowledge/insights/
```

### 查找概念
```bash
ls knowledge/concepts/
```

### 查看图谱
```bash
cat knowledge/knowledge-graph.mmd
```

### 打开 Web 界面
```bash
xdg-open knowledge/knowledge-graph.html
```

---

## 🚀 自动化工具

| 工具 | 功能 | 状态 |
|------|------|------|
| `auto-extract-v3.py` | 从 session 中提取 Q&A | ✅ |
| `auto-insights.py` | 从 Q&A 中提炼洞察 | ✅ |
| `auto-concepts.py` | 从 Q&A 中沉淀概念 | ✅ |
| `build-graph.py` | 建立概念关联和图谱 | ✅ |
| `sync-knowledge.sh` | 每日自动同步 | ✅ |

---

## 📚 项目间关联

| 项目 | 相关概念 | 应用方式 |
|------|----------|----------|
| **GLM 微调** | 先验证可行性再扩展, 断点续传 | PoC 验证 → 批量生成 |
| **投资监控** | 盗机哲学, 无为而治 | Cron 自动运行，把握时机 |
| **Grassroots** | 三条腿, 成本意识, 自动化思维 | 混合模式，零成本部署 |
| **读书项目** | 十六字心传, 盗机哲学 | 《黄帝阴符经》解读 |

---

## 🎓 Tang 的思维模式

### 技术偏好
- **可执行性**：优先考虑"如何让系统跑起来"
- **成本意识**：选择 Oracle Free Tier、零成本方案
- **自动化思维**：习惯用 Cron、GitHub Actions
- **调试友好**：先看日志，不猜测

### 决策风格
- **选项验证**：分析各方案优劣
- **风险意识**：关注成本、风险、失败
- **偏好稳妥**：倾向于"不会出错"的方案
- **渐进主义**：先做 PoC，再大规模部署

### 项目管理
- **清晰结构**：按项目分目录
- **独立配置**：每个项目有独立的数据和脚本
- **统一工作空间**：所有项目在 workspace/ 下
- **文档优先**：重要决策记录在 MD 文件中

---

## 🚀 定时同步

### 手动同步
```bash
bash tools/sync-knowledge.sh
```

### 自动同步（推荐）
使用 OpenClaw Scheduler 或 GitHub Actions 每日自动同步。

参考文档：`docs/OPENCLAW_SCHEDULER.md`

---

## 📖 知识价值

这 151 条知识条目建立了 Tang 的：

1. **完整思维体系**
   - 哲学：三条腿、十六字心传
   - 决策：先验证可行性再扩展
   - 技术：断点续传、无为而治

2. **实践经验沉淀**
   - GLM 微调：PoC 验证、数据质量优先
   - 投资监控：Cron 自动化、风险管理
   - Grassroots：成本意识、混合模式

3. **自动化工具链**
   - Q&A 自动提取
   - Insights 自动提炼
   - Concepts 自动沉淀
   - 关联自动建立
   - 图谱自动生成

这些知识可以：
- 指导新项目的决策
- 避免重复踩坑
- 复用成功模式
- 建立 Tang 独特的方法论

---

*Created: 2026-02-13 15:25*
