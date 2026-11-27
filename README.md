# agent-skills

可复用的 AI Agent 技能集合，涵盖面试准备、飞书文档操作和个股研究。技能以 Markdown 指令及参考资料为主，不是独立应用，也不会仅因克隆仓库而自动执行。

仓库原名 `claude-skills`，现名 `agent-skills`；默认分支为 `master`。已有本地目录 `~/Documents/Codex/claude-skills` 可以继续保留，避免影响技能软链接。

## 技能目录

| 技能 | 用途 | 主要外部条件 |
| --- | --- | --- |
| [interview-prep](interview-prep/SKILL.md) | 公司与 JD 调研、能力拆解、真实经历匹配、面试练习 | 目标公司/JD；联网调研能力；个性化分析需要真实经历 |
| [lark-doc](lark-doc/SKILL.md) | 读取、创建和修改飞书文档，处理文档图片等 | `lark-cli`、账号授权及所需权限；配套 `lark-shared` |
| [marvin-6211-analysis](marvin-6211-analysis/SKILL.md) | 个股深度研究、估值、风险、技术与事件分析 | 联网资料、OpenD、匹配的 Python SDK 及 `futuapi` 等辅助技能 |

`interview-prep/agents/openai.yaml` 提供界面元数据；`references/` 放参考文件。飞书与研究技能的详细使用说明分别见 [lark-doc README](lark-doc/README.md) 和 [个股研究 README](marvin-6211-analysis/README.md)。

## 安装到 Codex

以下使用当前维护者的 Mac 目录。新机器先克隆；已有工作副本只更新远程地址，不要重复克隆：

```bash
GIT_SSH=/usr/bin/ssh /usr/bin/git clone git@github.com:MarvinLi0216/agent-skills.git /Users/l.superman./Documents/Codex/claude-skills
/bin/mkdir -p /Users/l.superman./.codex/skills
```

确认目标不存在，或备份已有技能后，为需要的技能建立链接，例如：

```bash
/bin/ln -s /Users/l.superman./Documents/Codex/claude-skills/interview-prep /Users/l.superman./.codex/skills/interview-prep
```

其他技能使用对应目录名。已有同名技能时先比较内容，不要覆盖本机修改。Claude Code 可使用相同方式链接到实际的 `~/.claude/skills/` 目录；Windows 可复制整个技能目录，并在后续更新时再次同步。

## 使用示例

- 面试准备：“根据这份 JD，帮我准备这家公司的一面。”
- 飞书文档：“读取这份文档并整理关键结论。”
- 个股研究：“按照 6+2+1+1 框架分析 US.AAPL。”

在新会话检查技能是否被发现。收到技能指令不代表依赖已齐全：飞书要核实登录与权限；OpenD 要核实监听端口、账号行情权限和 SDK 品牌。仓库本身不附带 `lark-shared`、`futuapi` 或完整 OpenD 环境。

## 维护与改名迁移

```bash
/usr/bin/git -C /Users/l.superman./Documents/Codex/claude-skills remote set-url origin ssh://git@ssh.github.com:443/MarvinLi0216/agent-skills.git
/usr/bin/git -C /Users/l.superman./Documents/Codex/claude-skills remote -v
/usr/bin/git -C /Users/l.superman./Documents/Codex/claude-skills diff --check
```

更新安装链接时使用新远程仓库名，但不必同时重命名本地目录。拉取前先检查工作区，保留尚未提交的本地技能改动。

## 验证与限制

检查每个 `SKILL.md` 的 YAML 元数据、参考链接和依赖声明；在独立会话用真实需求验证触发与输出。飞书写入使用测试文档，涉及消息时遵循个人目标测试规则；交易研究先验证只读数据获取，不把生成研报当成已执行交易。

仓库没有统一自动化测试套件。安装脚本、行情权限、API 价格及各模型输出质量不由本仓库保证；不能用模型推测补齐缺失事实。

## 许可与来源

部分技能 README 声明 MIT，但仓库当前没有根 LICENSE 文件。使用或分发前应核对对应技能及外部依赖的许可，不将局部声明扩大到全部内容。

---
文档核对日期：2026-11-27（北京时间）。代码基线：`09ff4369c8c1`；本文不自动跟随数据或线上版本刷新。
