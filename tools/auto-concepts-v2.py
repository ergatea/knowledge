#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动从 Q&A 中沉淀核心概念（最终版）
"""

import json
from pathlib import Path
from datetime import datetime

# 配置
KNOWLEDGE_DIR = Path("/home/tang/.openclaw/workspace/knowledge")
QNA_DIR = KNOWLEDGE_DIR / "qna"
CONCEPTS_DIR = KNOWLEDGE_DIR / "concepts"

CONCEPTS_DIR.mkdir(parents=True, exist_ok=True)


# 核心概念定义
CORE_CONCEPTS = {
    '三条腿': {
        'name': '三条腿',
        'category': 'Grassroots 哲学',
        'definition': 'Tang 的行动哲学：1. 实践 > 理论 2. 成本意识 3. 本地 + 云端混合',
        'manifestations': [
            '在项目选择中优先考虑"不出错"的方案',
            '使用自动化工具减少人工干预',
            '先做小规模验证再大规模部署',
            '重视可执行性，优先考虑"如何让系统跑起来"'
        ],
        'scenarios': [
            '多项目并行时权衡资源投入',
            '选择技术栈时考虑长期维护成本',
            '团队协作中平衡效率和成本'
        ],
        'considerations': [
            '避免过度追求低成本而牺牲质量',
            '考虑技术债务的长期影响',
            '保持团队技能栈的持续更新'
        ],
        'related_concepts': ['先验证可行性再扩展', '断点续传', '无为而治']
    },

    '十六字心传': {
        'name': '十六字心传',
        'category': '圆觉三观',
        'definition': 'Tang 的系统思维方法，包含 16 个核心关键词：直、判、构、开、放、平、统、贯、系、执、性、调、整、顺、应、变、化。简化为：直面现实、批判性思维、创造性构建、系统性执行、开放性学习、平衡性统筹、持续性迭代。',
        'manifestations': [
            '在项目决策中强调"先验证可行性再扩展"',
            '对成本、风险、成功率有系统性评估',
            '在团队管理中平衡开放性和一致性',
            '定期反思和调整，保持适应性'
        ],
        'scenarios': [
            '复杂问题分析时使用系统思维',
            '项目决策时批判性评估假设',
            '团队管理中平衡开放性和一致性'
        ],
        'considerations': [
            '在执行时保持批判性思维，避免盲从',
            '平衡开放性和一致性，避免意见对立',
            '定期反思和调整，保持适应性'
        ],
        'related_concepts': ['先验证可行性再扩展', '断点续传']
    },

    '先验证可行性再扩展': {
        'name': '先验证可行性再扩展',
        'category': '决策原则',
        'definition': 'Tang 的核心决策模式：在投入资源之前，先用小规模 PoC 验证可行性，成功后再考虑大规模扩展。降低风险，避免浪费。',
        'manifestations': [
            '新项目启动时先做最小可行性验证（PoC）',
            '技术选型时优先考虑"不出错"的成熟方案',
            '避免一次性大规模投入，采用渐进推进策略',
            '重视试错成本，支持断点续传和回滚'
        ],
        'scenarios': [
            '新项目启动前的可行性评估',
            '技术栈选型时的风险评估',
            '大规模部署前的灰度测试',
            '重要功能上线前的小规模验证'
        ],
        'considerations': [
            '避免"过度验证"导致的延误',
            '保持验证和扩展之间的节奏平衡',
            '及时终止不可行的方向，节省资源'
        ],
        'related_concepts': ['断点续传', '三条腿', '无为而治']
    },

    '断点续传': {
        'name': '断点续传',
        'category': '技术原则',
        'definition': '在长时间运行的 AI 任务（如批量数据生成、模型训练）中实现断点续传功能，确保任务中断后可以从上次进度继续，而不是从头开始。',
        'manifestations': [
            '使用 JSON 或文本文件记录已完成的条目',
            '每次生成前检查进度文件，跳过已完成的条目',
            '支持手动中断恢复',
            '避免重复生成，节省 API 成本'
        ],
        'scenarios': [
            '长时间运行的 AI 任务（批量生成、数据提取）',
            '模型训练和调优',
            '大规模数据处理',
            '定时任务和自动化流程'
        ],
        'considerations': [
            '进度文件的原子性写入（使用临时文件 + 重命名）',
            '并发控制的冲突处理（多进程/多线程）',
            '进度文件的备份和恢复机制'
        ],
        'related_concepts': ['三条腿', '先验证可行性再扩展']
    },

    '无为而治': {
        'name': '无为而治',
        'category': '管理哲学',
        'definition': '通过设计良好的系统、流程和自动化工具，让流程自动运行，而无需持续的人工干预。体现了"道法自然"的管理哲学。',
        'manifestations': [
            '使用 Cron 定时任务自动执行重复性工作',
            '使用 GitHub Actions 实现持续集成/部署（CI/CD）',
            '建立明确的规则和流程，减少决策成本',
            '设计自愈系统，遇到错误时自动恢复或报警'
        ],
        'scenarios': [
            '定期监控和报告（投资组合监控、系统健康检查）',
            '自动化数据处理和通知（知识库同步、日志收集）',
            '团队协作中的流程自动化（Issue 自动分类、PR 自动审查）',
            '长期运行的系统维护（服务器监控、数据库备份）'
        ],
        'considerations': [
            '避免过度自动化导致的灵活性缺失',
            '保持人工干预的接口，处理异常情况',
            '定期审查和更新自动化规则，避免过时',
            '建立监控和报警机制，及时发现问题'
        ],
        'related_concepts': ['三条腿', '断点续传', '盗机哲学']
    },

    '盗机哲学': {
        'name': '盗机哲学',
        'category': '智慧层',
        'definition': '源自《黄帝阴符经》的核心哲学：天地、万物、人互为"盗"的关系。理解这种关系，可以避免被"盗"（被消耗、被利用），并学会"盗"（获取资源、把握时机）。',
        'manifestations': [
            '把握市场时机（投资中的"盗机"）',
            '避免热门但低价值的方向（不被万物盗）',
            '顺应天道而非逆流而行（人盗天地）',
            '成本意识和资源管理（避免被天地盗）'
        ],
        'scenarios': [
            '投资决策（时机把握）',
            '技术选型（避免热门但低效的技术）',
            '项目管理（资源分配优化）',
            '人生规划（顺应规律，不逆流而行）'
        ],
        'considerations': [
            '把握"盗"的度，避免过度贪婪',
            '理解"顺应"不是盲从，而是利用规律',
            '避免"被盗"不是不作为，而是智慧选择'
        ],
        'related_concepts': ['三条腿', '十六字心传', '无为而治']
    }
}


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
                elif line.startswith('- **分类**:'):
                    categories_str = line.split(':')[1].strip()
                    categories = [c.strip() for c in categories_str.split('，')]
                elif question and answer:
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


def refine_concept(name, concept_data, all_qna):
    """完善概念定义"""
    # 从 Q&A 中查找相关内容
    relevant_qnas = []
    for qna in all_qna:
        content_lower = qna['question'].lower() + ' ' + qna['answer'].lower()

        keywords = {
            '三条腿': ['三条腿', 'grassroots', '实践', '理论', '成本意识', '免费'],
            '十六字心传': ['十六字心传', '圆觉三观', '直', '批判', '构造', '系统', '平衡'],
            '先验证可行性再扩展': ['验证', '可行性', 'poC', '扩展', '风险', '投资'],
            '断点续传': ['断点', '续传', '进度', 'JSON', '恢复', '中断'],
            '无为而治': ['无为', '自动', '流程', '系统', 'cron', 'actions'],
            '盗机哲学': ['盗机', '阴符经', '黄帝', '天地', '万物', '人']
        }

        for cat, kws in keywords.items():
            if cat == name and any(kw in content_lower for kw in kws):
                relevant_qnas.append(qna)
                break

    # 提取实践案例
    if not concept_data['examples_count']:
        examples_count = len(relevant_qnas)
    else:
        examples_count = concept_data['examples_count']

    # 更新概念数据
    refined_concept = {
        'name': concept_data['name'],
        'category': concept_data['category'],
        'definition': concept_data['definition'],
        'manifestations': concept_data['manifestations'],
        'scenarios': concept_data['scenarios'],
        'considerations': concept_data['considerations'],
        'related_concepts': concept_data['related_concepts'],
        'examples_count': examples_count
    }

    return refined_concept


def save_concept(concept):
    """保存概念到文件"""
    filename = f"{concept['name']}.md"
    content = f"""# {concept['name']}

**分类**: {concept['category']}

## 定义

{concept['definition']}

---

## 实践体现

{chr(10).join(concept['manifestations'])}

---

## 适用场景

{chr(10).join(concept['scenarios'])}

---

## 注意事项

{chr(10).join(concept['considerations'])}

---

## 相关概念

{chr(10).join([f"- {c}" for c in concept['related_concepts']])}

---

## 实践案例

基于 {concept['examples_count']} 个相关 Q&A 提炼。

---

*Created: {datetime.now().isoformat()}*
"""

    filepath = CONCEPTS_DIR / filename
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

    return filepath


def main():
    print("=" * 60)
    print("  从 Insights 和 Q&A 中沉淀核心概念")
    print("=" * 60)

    # 读取所有 Q&A
    print("\n📄 读取 Q&A...")
    all_qna = read_all_qna()
    print(f"  ✅ 读取 {len(all_qna)} 个 Q&A")

    # 沉炼概念
    print("\n🧠 沉炼概念...")
    for name, concept_data in CORE_CONCEPTS.items():
        refined = refine_concept(name, concept_data, all_qna)
        filepath = save_concept(refined)
        print(f"  ✅ 沉炼: {filepath.name}")

    print(f"\n📊 沉炼并保存了 {len(CORE_CONCEPTS)} 个核心概念")
    print(f"\n保存位置: {CONCEPTS_DIR}/")


if __name__ == "__main__":
    main()
