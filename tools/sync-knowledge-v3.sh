#!/bin/bash
# -*- coding: utf-8 -*-
"""
Knowledge 库每日同步 Cron 脚本（修复版 v3）
"""

# 配置
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
KNOWLEDGE_DIR="$(dirname "$SCRIPT_DIR")"
LOG_DIR="$KNOWLEDGE_DIR/logs"
LOG_FILE="$LOG_DIR/sync-$(date +%Y%m%d).log"

# 创建日志目录
mkdir -p "$LOG_DIR"

# 日志函数
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" >> "$LOG_FILE"
}

# 切换到脚本目录
cd "$SCRIPT_DIR" || exit 1

log "🚀 开始 Knowledge 库每日同步"

# 1. 检查是否有新的 Q&A 需要提取
log "📄 步骤 1: 检查对话历史"

# 这里的逻辑可以扩展，先保持简单
# 实际的 Q&A 提取应该在单独的脚本中完成

# 2. 添加新文件到 Git（如果需要）
log "📋 步骤 2: 添加文件到 Git"

cd "$KNOWLEDGE_DIR"

# 添加所有新增和修改的文件
git add . >> "$LOG_FILE" 2>&1

# 3. 提交更改
log "📝 步骤 3: 提交更改"

# 获取当前状态
status_output=$(git status --short)
if [ -n "$status_output" ]; then
    # 如果有更改，创建提交
    git commit -m "chore: Knowledge Base auto sync - $(date '+%Y-%m-%d %H:%M')" >> "$LOG_FILE" 2>&1
    COMMIT_STATUS=$?
else
    log "没有更改需要提交"
    COMMIT_STATUS=0
fi

# 4. 推送到 GitHub
log "📤 步骤 4: 推送到 GitHub"

# 检查是否有远程仓库
if git remote | grep -q origin; then
    # 如果有更改，推送
    if [ $COMMIT_STATUS -eq 0 ]; then
        log "没有更改，跳过推送"
    else
        git push origin main >> "$LOG_FILE" 2>&1
        PUSH_STATUS=$?
    fi
else
    log "没有配置远程仓库，跳过推送"
    PUSH_STATUS=0
fi

# 总结
log "📊 完成！"
log "- 提交状态: $([ $COMMIT_STATUS -eq 0 ] && echo '成功' || echo '失败')"
log "- 推送状态: $([ $PUSH_STATUS -eq 0 ] && echo '成功' || echo '失败')"

# 清理旧日志（保留最近 7 天）
find "$LOG_DIR" -name "sync-*.log" -mtime +7 -delete 2>/dev/null

log "✅ Knowledge 库同步完成"
log "日志已保存到: $LOG_FILE"

exit 0
