# 6+2+1 个股深度分析 Skill

Claude Code / Codex 个股深度分析框架，输出完整研报：Executive Summary、标的速览、商业模式、管理层、财务、估值、行业（含上下游与同业对比）、技术面（含量化回测）、投资逻辑、风险、持续跟踪事项、预期与时间节奏。

## 安装

本版本需安装整个 skill 目录（包含 `references/` 与 `scripts/`），不能只下载 `SKILL.md`。为保持兼容，安装标识仍为 `marvin-6211-analysis`，报告框架已更新为 6+2+1。

Claude Code：将仓库中的整个 `marvin-6211-analysis` 目录放入个人 skills 目录，或创建指向该目录的软链接。

Codex（推荐保留 Git 工作副本，便于迭代）：

```bash
/usr/bin/git clone git@github.com:MarvinLi0216/agent-skills.git ~/Documents/Codex/claude-skills
/bin/ln -s ~/Documents/Codex/claude-skills/marvin-6211-analysis ~/.codex/skills/marvin-6211-analysis
```

安装完成后，在下一轮 Claude Code / Codex 对话中即可使用。

## 前置依赖

### 1. Futu OpenD 或 Moomoo OpenD（行情取数路径，二选一）

Skill 可通过 OpenD 获取行情和财务数据，并结合公司公告、监管文件及行业原始资料。OpenD 不可用时尝试其他可核验来源，对仍缺失数据标明影响。支持：

- Futu OpenD：https://www.futunn.com/download/openAPI
- Moomoo OpenD：https://openapi.moomoo.com/
- 两者默认监听 `127.0.0.1:11111`；如修改过配置，请使用实际 host/port
- 使用对应平台账号登录，实际行情权限取决于账号、地区及订阅

### 2. Python 环境

Futu OpenD：

```bash
/usr/bin/python3 -m pip install futu-api pandas numpy
```

Moomoo OpenD：

```bash
/usr/bin/python3 -m pip install moomoo-api pandas numpy
```

此外还需要本 Skill 引用的 `futuapi` 辅助脚本。Moomoo OpenD 只能替代 OpenD 运行时，不会自动提供这些脚本；辅助脚本导入的 Python 模块必须与当前 SDK 兼容。

最低版本要求：Python 3.8+

### 3. 验证安装

Futu SDK：

```bash
/usr/bin/python3 -c "from futu import OpenQuoteContext; ctx = OpenQuoteContext(host='127.0.0.1', port=11111); print('OK'); ctx.close()"
```

Moomoo SDK：

```bash
/usr/bin/python3 -c "from moomoo import OpenQuoteContext; ctx = OpenQuoteContext(host='127.0.0.1', port=11111); print('OK'); ctx.close()"
```

输出 `OK` 即表示连接正常。

## 使用方法

在 Claude Code 中直接输入以下任意格式：

```
分析 US.AAPL
深度分析 HK.00700
SH.600519 怎么样
腾讯能不能买
NVDA 估值
```

### 支持的市场

| 市场 | 代码格式 | 示例 |
|------|----------|------|
| 美股 | US.XXXX | US.AAPL, US.NVDA |
| 港股 | HK.XXXXX | HK.00700, HK.09988 |
| 沪市 | SH.XXXXXX | SH.600519 |
| 深市 | SZ.XXXXXX | SZ.000001 |

也可以直接输入公司名称（如"苹果"、"茅台"），Skill 会自动匹配代码。

## 输出内容

完整报告包含 Executive Summary、标的速览、九个主体模块和近两周消息面快照：

报告按商业模式、管理层、财务、估值、行业分析、技术分析的顺序展开；研究时提前核验行业与可比数据用于估值，完整同业比较集中于第五章行业分析。

**6 项证据分析：**
1. 商业模式：分业务收入/利润、单位经济性、协同与护城河；明确宽/窄/无/证据不足、趋势及失效条件。
2. 管理层：履历、战略执行、资本配置、治理、激励与内部人交易。
3. 财务：五年与最新季度/TTM、行业指标、三表、盈利质量、偿债、分红回购。
4. 估值：DCF/PE/PB/PS、必要时SOTP、情景估值、敏感性、市场隐含预期。
5. 行业：生命周期、供需、竞争、上下游、定价权及利润传导；纳入完整同业比较（规模、增长、盈利、效率、护城河与估值差异）。
6. 技术分析：趋势、支撑阻力、信号、三类策略回测与买入持有基准。

**2 项综合判断：** 投资逻辑与风险，保留机构持仓、卖空等分析，并列明证据、反证与证伪条件。

**1 项持续跟踪：** 事项、基线、公司指引/共识/研究预期、触发阈值、观察窗口和更新动作；保留未来三个月事件日历，覆盖更长期验证。

正文模板与取数见 `SKILL.md`；估值规则采用业务驱动、证据选择倍数及分部模型，计算辅助见 `scripts/valuation_math.py`；研究深度及视频参考记录见 `references/research-depth.md`；回测执行与验证口径见 `references/backtest.md`。视频通过公开文字稿参考，具体公司事实须另行核验。

v0.10.0 在九章模板中固定章结论，正文解释关键因果，完整数据与模型置于附录。重要软件/服务价值的付费驱动、单位、会计调整、资本现金与股份桥接见 `references/model-integrity.md`。用户要求对照外部研报时，按 `references/benchmark-review.md` 区分时点、事实与假设，不以目标价一致作为验收标准。

估值算术边界测试见 `scripts/test_valuation.py`。模板同时要求经营利润率可行性、经营资产与折旧滚动、融资租赁口径、再投资兑现时滞、权益索取权及余额时点校验。测试通过不等于预测假设正确，实际研报仍须独立复核证据、因果、反证和跟踪闭环。

## 注意事项

- 分析结果仅供参考，不构成投资建议
- 行情是否延迟取决于市场及账户权限，报告标注实际报价时间与延迟状态。
- 研究成本取决于业务复杂度、资料可得性和验证工作量；数据不足时披露局部限制，不补造结论。

## License

MIT
