#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动生成概念关联和 Mermaid 知识图谱（最终版）
"""

import json
from pathlib import Path
from datetime import datetime

# 配置
KNOWLEDGE_DIR = Path("/home/tang/.openclaw/workspace/knowledge")
CONCEPTS_DIR = KNOWLEDGE_DIR / "concepts"
CONCEPT_RELATIONS_FILE = KNOWLEDGE_DIR / "concept-relations.md"
GRAPH_FILE = KNOWLEDGE_DIR / "knowledge-graph.mmd"


def read_all_concepts():
    """读取所有概念"""
    concepts = {}
    for concept_file in sorted(CONCEPTS_DIR.glob("*.md")):
        with open(concept_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 简单解析
        lines = content.split('\n')
        name = ""
        category = ""
        related = []
        
        for line in lines:
            if line.startswith('# ') and not name:
                name = line.lstrip('#').strip()
            elif line.startswith('**分类**'):
                category = line.split(':')[1].strip()
            elif line.startswith('- ') and '相关' not in line:
                related_name = line.lstrip('- ').strip()
                if related_name:
                    related.append(related_name)
        
        if name:
            concepts[name] = {
                'category': category,
                'related': related
            }
    
    return concepts


def generate_relations(concepts):
    """生成概念关联"""
    relations = [
        {
            'source': '三条腿',
            'target': '先验证可行性再扩展',
            'type': '实践原则',
            'description': 'Grassroots 的实践导向要求先验证可行性'
        },
        {
            'source': '三条腿',
            'target': '断点续传',
            'type': '成本意识',
            'description': '成本意识要求避免重复工作，支持断点续传'
        },
        {
            'source': '三条腿',
            'target': '无为而治',
            'type': '自动化思维',
            'description': '自动化思维体现无为而治的理念'
        },
        {
            'source': '三条腿',
            'target': '盗机哲学',
            'type': '成本意识',
            'description': '三条腿的成本意识与盗机哲学把握时机相通'
        },
        {
            'source': '十六字心传',
            'target': '先验证可行性再扩展',
            'type': '决策风格',
            'description': '十六字心传的批判性思维支持验证优先的决策模式'
        },
        {
            'source': '十六字心传',
            'target': '断点续传',
            'type': '系统思维',
            'description': '十六字心传的系统思维支持断点续传的设计'
        },
        {
            'source': '先验证可行性再扩展',
            'target': '断点续传',
            'type': '实现方式',
            'description': '验证优先的决策需要断点续传来降低试错成本'
        },
        {
            'source': '无为而治',
            'target': '盗机哲学',
            'type': '哲学关联',
            'description': '无为而治是顺应天道，盗机哲学是把握天道时机'
        }
    ]
    
    return relations


def generate_mermaid_graph(concepts, relations):
    """生成 Mermaid 知识图谱"""
    mermaid_graph = """mindmapRoot((Knowledge Graph))
    (哲学体系)
        (Grassroots 哲学)
            三条腿
                (实践 > 理论)
                (成本意识)
                (本地 + 云端混合)
        (圆觉三观)
            十六字心传
                (直面现实)
                (批判性思维)
                (创造性构建)
                (系统性执行)
                (开放性学习)
                (平衡性统筹)
                (持续性迭代)
    (方法论层)
        (决策原则)
            先验证可行性再扩展
                (PoC 验证 > 大规模投入)
                (降低风险)
                (避免浪费)
        (技术原则)
            断点续传
                (长时间任务支持中断恢复)
                (避免重复工作)
                (节省 API 成本)
        (管理哲学)
            无为而治
                (通过设计良好系统让流程自动化)
                (Cron 自动运行)
                (GitHub Actions 自动化)
        (投资哲学)
            盗机哲学
                (把握时机)
                (避免被消耗)
                (获取资源)
    (概念关联)
"""
    
    # 添加概念关联
    for rel in relations:
        mermaid_graph += f"    {rel['source']}\n"
        mermaid_graph += f"        {rel['target']} : {rel['type']}\n"
    
    mermaid_graph += """\n"""
    
    return mermaid_graph


def save_relations_file(relations):
    """保存关联文件"""
    content = f"""# 概念关联索引

**最后更新**: {datetime.now().strftime('%Y-%m-%d %H:%M')}

---

## 层次结构

### 哲学/世界观层
- 三条腿 (Grassroots 哲学)
- 十六字心传 (圆觉三观)

### 方法论层
- 先验证可行性再扩展 (决策原则)

### 实践/技术层
- 断点续传 (技术原则)
- 无为而治 (管理哲学)
- 盗机哲学 (投资哲学)

---

## 概念关系

"""
    
    for i, rel in enumerate(relations, 1):
        content += f"### {i}. {rel['source']} → {rel['target']}\n\n"
        content += f"**类型**: {rel['type']}\n\n"
        content += f"**说明**: {rel['description']}\n\n"
    
    content += """---

## 影响网络

```
三条腿 ──────┬─ 先验证可行性再扩展
         ├─────┴─ 断点续传
         ├─────┴─ 无为而治
         └─────┴─ 盗机哲学

十六字心传 ──────┬─ 先验证可行性再扩展
           └──────┴─ 断点续传
```

---

*Created: {datetime.now().isoformat()}*
"""
    
    with open(CONCEPT_RELATIONS_FILE, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return CONCEPT_RELATIONS_FILE


def save_graph_file(mermaid_graph):
    """保存 Mermaid 图谱文件"""
    content = f"""# Knowledge Graph

**最后更新**: {datetime.now().strftime('%Y-%m-%d %H:%M')}

---

## Mermaid 知识图谱

```mermaid
{mermaid_graph}
```

---

## 概念说明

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

**盗机哲学** (投资哲学)
- 把握时机
- 避免被消耗
- 获取资源

---

*Created: {datetime.now().isoformat()}*
"""
    
    with open(GRAPH_FILE, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return GRAPH_FILE


def main():
    print("=" * 60)
    print("  自动生成概念关联和知识图谱")
    print("=" * 60)
    
    # 读取概念
    print("\n📄 读取概念...")
    concepts = read_all_concepts()
    print(f"  ✅ 读取 {len(concepts)} 个概念")
    
    # 生成关联
    print("\n🔗 生成关联...")
    relations = generate_relations(concepts)
    print(f"  ✅ 生成 {len(relations)} 个关联")
    
    # 生成 Mermaid 图谱
    print("\n📊 生成 Mermaid 图谱...")
    mermaid_graph = generate_mermaid_graph(concepts, relations)
    print(f"  ✅ 生成 Mermaid 图谱")
    
    # 保存关联文件
    print("\n💾 保存关联文件...")
    relations_file = save_relations_file(relations)
    print(f"  ✅ 保存: {relations_file.name}")
    
    # 保存图谱文件
    print("\n💾 保存图谱文件...")
    graph_file = save_graph_file(mermaid_graph)
    print(f"  ✅ 保存: {graph_file.name}")
    
    print(f"\n📊 完成！关联和图谱已保存")
    print(f"\n保存位置: {KNOWLEDGE_DIR}/")


if __name__ == "__main__":
    main()
