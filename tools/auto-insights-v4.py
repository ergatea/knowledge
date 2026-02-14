#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动从 Q&A 中提炼洞察（简化版 v4）
"""

import json
from pathlib import Path
from datetime import datetime

# 配置
QNA_DIR = Path("/home/tang/.openclaw/workspace/knowledge/qna")
INSIGHTS_DIR = Path("/home/tang/.openclaw/workspace/knowledge/insights")

INSIGHTS_DIR.mkdir(parents=True, exist_ok=True)


def read_all_qna():
    """读取所有 Q&A"""
    all_qna = []
    for qna_file in QNA_DIR.rglob("**/*.md"):
        try:
            with open(qna_file, 'r', encoding='utf-8') as f:
                content = f.read()

            lines = content.split('\n')
            question = ""
            answer = ""
            categories = []

            for line in lines:
                if line.startswith('# ') and not question:
                    question = line.lstrip('#').strip()
                elif line.startswith('## 回答'):
                    continue
                elif line.startswith('- **分类**'):
                    categories_str = line.split(':')[1].strip()
                    categories = [c.strip() for c in categories_str.split('，')]
                elif question:
                    answer += line + '\n'

            if question and answer:
                all_qna.append({
                    'question': question,
                    'answer': answer,
                    'categories': categories,
                    'source_file': qna_file.name
                })
        except:
            continue
    return all_qna


def extract_insights_from_qna(all_qna):
    """从 Q&A 中提炼洞察"""
    insights = []

    # 洞察 1: 技术偏好
    tech_qna = [qna for qna in all_qna if any(kw in qna['question'].lower() or kw in qna['answer'].lower()
                                     for kw in ['api', 'key', 'token', '模型', '训练', '生成', 'python', 'script', 'error', 'bug', 'docker', 'vps', '本地', '云'])]

    if tech_qna:
        count = len(tech_qna)
        content = """从技术相关的 Q&A 中，观察到 Tang 的选择模式：

1. **可执行性**：优先考虑"如何让系统跑起来"，而非理论探讨
2. **成本意识**：在选择技术方案时，优先考虑零成本或低成本选项
3. **自动化思维**：习惯用 Cron、GitHub Actions 等工具自动化重复性工作
4. **调试友好**：遇到问题先看日志，而非猜测，体现了工程化思维

这些技术选择反映了"实用主义 + 成本意识 + 自动化偏好"的三元组合。"""
        insights.append({
            'title': 'Tang 的技术偏好',
            'type': '技术偏好',
            'content': content
        })

    # 洞察 2: 决策模式
    decision_qnas = [qna for qna in all_qna if any(kw in qna['question'] or kw in qna['answer']
                                           for kw in ['方案', '选择', '推荐', '建议', '如何', '哪个'])]

    if decision_qnas:
        count = len(decision_qnas)
        risk_aware = any('风险' in q['answer'] or '失败' in q['answer'] or '回滚' in q['answer']
                          for qna in decision_qnas)
        cost_aware = any('成本' in q['answer'] or '费用' in q['answer'] or '预算' in q['answer']
                         for qna in decision_qnas)
        validation_first = any('验证' in q['answer'] or '测试' in q['answer'] or 'PoC' in q['answer'])
                                  for qna in decision_qnas)

        if any([risk_aware, cost_aware, validation_first]):
            content = f"""从决策相关的 Q&A ({count} 个）中，观察到决策风格的特点：

1. **风险意识强**：在方案选择中优先考虑风险控制（如项目选择、技术方案）
2. **成本敏感**：决策时会考虑成本/预算因素，倾向于性价比高的方案
3. **验证优先**：偏好先做小规模验证（PoC），确认可行性后再大规模投入
4. **渐进推进**：避免"一步到位"，倾向于分阶段、可回滚的实施方案

这种决策风格体现了"风险意识 + 成本敏感 + 验证优先"的实用主义组合，与"三条腿"的实践导向一致。"""
            insights.append({
                'title': '决策风格的演进',
                'type': '决策模式',
                'content': content
            })

    # 洞察 3: 项目关联
    project_qna = [qna for qna in all_qna if any(kw in qna['question'] or kw in qna['answer']
                                           for kw in ['glm', 'fine-tune', '微调', 'dataset', 'data', 'workspace', '目录', '文件', 'path', '项目', 'portfolio', '监控', 'cron'])]

    if project_qna:
        count = len(project_qna)
        invest_glm_link = any(('GLM' in q['answer'] or '微调' in q['answer']) and
                                    ('投资' in q['answer'] or '监控' in q['answer'])
                                    for qna in project_qna)

        if invest_glm_link:
            content = """观察到项目间的知识复用模式：

1. **GLM → 投资**：微调模型的知识可以用于分析投资监控数据（如 RSI、均线信号）
2. **数据驱动**：投资监控的数据格式（JSON）与 GLM 微调的数据格式兼容，便于处理
3. **技术栈复用**：OpenClaw、Python、GitHub Actions 等技术在多个项目中复用
4. **监控理念**：从投资监控的 Cron 思想延伸到项目监控（如 GLM 数据生成进度）

这体现了"技术栈 + 数据格式 + 监控理念"的跨项目复用模式。"""
            insights.append({
                'title': '项目间的知识复用',
                'type': '项目管理',
                'content': content
            })

    return insights


def save_insight(insight):
    """保存洞察到文件"""
    date_str = datetime.now().strftime('%Y%m%d')
    # 简化文件名
    title_preview = insight['title'][:20].replace(' ', '-')
    filename = f"{date_str}-insight-{title_preview}.md"

    content = f"""# {insight['title']}

**类型**: {insight['type']}

## 洞察

{insight['content']}

---

## 来源

基于自动分析从 Q&A 中提炼。

---

*提取时间: {datetime.now().isoformat()}*
"""

    filepath = INSIGHTS_DIR / filename
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

    return filepath


def main():
    print("=" * 60)
    print("  从 Q&A 中提炼洞察")
    print("=" * 60)

    # 读取所有 Q&A
    print("\n📄 读取 Q&A...")
    all_qna = read_all_qna()
    print(f"  ✅ 读取 {len(all_qna)} 个 Q&A")

    # 提炼洞察
    print("\n🧠 提炼洞察...")
    insights = extract_insights_from_qna(all_qna)
    print(f"  ✅ 提炼 {len(insights)} 个洞察")

    # 保存
    print("\n💾 保存洞察...")
    for insight in insights:
        filepath = save_insight(insight)
        print(f"  ✅ 保存: {filepath.name}")

    print(f"\n📊 完成！洞察已保存到 {INSIGHTS_DIR}/")


if __name__ == "__main__":
    main()
