#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动提取历史对话到 Knowledge 库（最终版 v3）
"""

import json
import os
import re
from pathlib import Path
from datetime import datetime

# 配置
SESSIONS_DIR = Path("/home/tang/.openclaw/agents/main/sessions")
KNOWLEDGE_DIR = Path("/home/tang/.openclaw/workspace/knowledge")
QNA_DIR = KNOWLEDGE_DIR / "qna"

# 创建目录
for d in [QNA_DIR]:
    d.mkdir(parents=True, exist_ok=True)


def extract_text_from_message(msg_dict):
    """从消息对象中提取文本"""
    msg = msg_dict.get('message', {})
    content = msg.get('content', '')
    
    if isinstance(content, dict):
        if 'text' in content:
            return content['text']
    elif isinstance(content, str):
        return content
    elif isinstance(content, list):
        texts = []
        for item in content:
            if isinstance(item, dict) and 'text' in item:
                texts.append(item['text'])
        return '\n'.join(texts)
    return ''


def extract_messages_from_session(session_file):
    """从 session 文件中提取消息"""
    messages = []
    with open(session_file, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                data = json.loads(line)
                if data.get('type') == 'message':
                    text = extract_text_from_message(data)
                    role = data.get('message', {}).get('role', 'unknown')
                    if text:
                        messages.append({'role': role, 'content': text})
            except json.JSONDecodeError:
                continue
    return messages


def extract_qna_from_messages(session_id, messages):
    """从对话中提取 Q&A 对"""
    qna_pairs = []

    for i in range(len(messages) - 1):
        current = messages[i]
        next_msg = messages[i + 1]

        if current['role'] == 'user' and next_msg['role'] == 'assistant':
            question = current['content'].strip()
            answer = next_msg['content'].strip()

            # 过滤条件
            if len(question) < 10 or len(answer) < 20:
                continue

            # 过滤简单的确认词
            skip_patterns = ['好的', '是的', '确认', '明白', '继续', '谢谢', '开始', '哪里', '什么关系']
            if any(p in question for p in skip_patterns):
                continue

            # 提取关键词用于分类
            keywords = {
                '技术': ['api', 'key', 'token', '模型', '训练', '生成', 'python', 'script', 'error', 'bug', 'docker', 'vps', '本地', '云'],
                '项目': ['glm', 'fine-tune', '微调', 'dataset', 'data', 'workspace', '目录', '文件', 'path', '项目', 'portfolio', '监控', 'cron'],
                '哲学': ['思考', '观点', '理解', '洞察', '启发', '意义', '人生', '世界观', '阴符', '道德经', '孙子兵法'],
                '投资': ['股票', '监控', '组合', '买卖', '持仓', '风险', '收益', 'RSI', '均线', '死叉', '见顶'],
            }

            categories = []
            for cat, kws in keywords.items():
                if any(kw in question.lower() or kw in answer.lower() for kw in kws):
                    categories.append(cat)

            if not categories:
                categories = ['其他']

            qna_pairs.append({
                'question': question,
                'answer': answer,
                'categories': categories,
                'session_id': session_id,
                'timestamp': datetime.now().isoformat()
            })

    return qna_pairs


def save_qna(qna):
    """保存 Q&A 到文件"""
    if not qna['categories']:
        return

    # 确定子目录
    category_mapping = {
        '技术': '技术问题',
        '项目': '项目相关',
        '哲学': '哲学思考',
        '投资': '投资相关',
        '其他': '其他'
    }
    
    category = qna['categories'][0]
    category_dir = QNA_DIR / category_mapping.get(category, category)
    category_dir.mkdir(parents=True, exist_ok=True)

    # 生成文件名
    date_str = datetime.now().strftime('%Y%m%d')
    question_preview = re.sub(r'[^\w\u4e00-\u9fff]', '-', qna['question'][:30])
    filename = f"{date_str}-qna-{question_preview}.md"

    # 生成内容
    content = f"""# {qna['question']}

## 回答

{qna['answer']}

---

## 元数据

- **日期**: {qna['timestamp']}
- **Session**: {qna['session_id']}
- **分类**: {', '.join(qna['categories'])}

---

"""

    filepath = category_dir / filename
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

    return filepath


def main():
    print("=" * 60)
    print("  自动提取历史对话到 Knowledge")
    print("=" * 60)

    # 获取所有 session 文件
    session_files = sorted(SESSIONS_DIR.glob('*.jsonl'), key=lambda p: p.stat().st_mtime, reverse=True)

    print(f"\n找到 {len(session_files)} 个 session 文件\n")

    total_extracted = 0
    total_files = 0

    # 只处理最近 10 个 session（避免处理过多）
    for session_file in session_files[:10]:
        session_id = session_file.stem
        total_files += 1

        print(f"📄 处理: {session_id}")

        # 解析 session
        messages = extract_messages_from_session(session_file)
        if not messages:
            continue

        # 提取 Q&A
        qna_pairs = extract_qna_from_messages(session_id, messages)
        
        if not qna_pairs:
            print(f"  ⚠️  没有提取到 Q&A")
            continue

        print(f"  ✅ 提取 {len(qna_pairs)} 对 Q&A")

        # 保存
        for qna in qna_pairs:
            filepath = save_qna(qna)
            total_extracted += 1
            # 只显示第一个
            if total_extracted <= 3:
                print(f"    → {filepath.parent.name}/{filepath.name}")

        print()

    print(f"📊 总计: 处理 {total_files} 个新 session，提取 {total_extracted} 对 Q&A")
    print(f"\n保存位置: {KNOWLEDGE_DIR}/qna/")


if __name__ == "__main__":
    main()
