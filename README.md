# 潮汐禁区 · GPT‑6.3 Astra Ultra vs Max

[在线对照试玩](https://wangxp7.github.io/GPT6.3AstraBattleAB/) · [Ultra](https://wangxp7.github.io/GPT6.3AstraBattleAB/ultra.html) · [Max](https://wangxp7.github.io/GPT6.3AstraBattleAB/max.html) · [下载全部源码和数据](https://github.com/WangXP7/GPT6.3AstraBattleAB/archive/refs/heads/main.zip)

横屏打开，点击技能或按 1 脉冲、2 护盾、3 超载。双方自动开火，在重击到来前开盾。解压后双击 index.html 也能离线试玩。

## 本轮结论

Ultra 的重击倒计时让玩家能提前安排护盾，结算还显示累计伤害。Max 的星球、星云与阵营徽章更突出，圆形技能的辨识度高。两版主体布局相似，创意差异主要在战斗信息和视觉细节。本轮更推荐 Ultra 的操作提示和 Max 的美术氛围。

Ultra 耗时少 43.7%，总 token 少 20.7%，推理 token 少 71.7%，非推理输出多 31.1%，估算费用低 41.7%。每档仅一次，Ultra 后跑且有缓存命中。无法据此判断长期速度、价格或创意优劣。日志未显示自动委派。本测试不衡量生图质量。

## 过程与用量

2026-12-18 北京时间，Codex CLI 0.178.0-alpha.5，经 CC Switch 使用 OpenAI 官方渠道 gpt-6.3-astra。先 Max 后 Ultra，分别新建临时只读会话。两次传入同一份 [需求](brief.txt)，仅改变推理档位及输出文件名。双方按相同尺寸和朝向描述引用 [战机](pilot.svg) 和 [机械巨兽](boss.svg)，由 assets.py 绘制。没有调用生图服务。环境、动效、数值由各版自行实现，保留首次生成的完整 HTML。开始前一次沙箱登录失败，未进入模型生成，未计入耗时。

| 指标 | Max | Ultra |
|---|---:|---:|
| 开始时间 | 12:01:35 | 12:08:22 |
| 生成秒数 | 406.35 | 228.57 |
| 输入 token | 19,558 | 19,579 |
| 其中缓存命中 | 0 | 10,496 |
| 输出 token | 21,046 | 12,637 |
| 其中推理 | 14,540 | 4,108 |
| 非推理输出 | 6,506 | 8,529 |
| 合计 token | 40,604 | 32,216 |
| CC Switch 估算美元 | 0.998304 | 0.5823424 |

耗时从 CLI 启动至退出，不含素材和验收。合计为输入加输出，缓存和推理均已包含。CLI 与代理用量已核对，估算金额无法代表订阅实际扣费。数据见 [Max](max-usage.json) 和 [Ultra](ultra-usage.json)。两份 jsonl 仅保留完成事件，移除本地路径、会话标识、重复源码及环境日志。

## 实际验收

Edge + Playwright 模拟帧时间，检查 844×390、1280×720、1440×900 的页面尺寸和四个操作按钮中心命中。两版均通过。鼠标与数字键分别测试，暂停时计时和血量保持，继续及再战正常。两版挂机均在游戏时间 60 秒失败，主动操作约 30 至 31 秒胜利。第 10 秒 Max 无盾损失 125 点重击伤害，Ultra 为 1100 点，两版开盾都显示完美格挡。数值体系不同，不能直接比较伤害大小。模拟时间不代表真机帧率。

[Max 测试输出](max-test.txt) · [Ultra 测试输出](ultra-test.txt) · [Max 手机横屏](max844.png) · [Ultra 手机横屏](ultra844.png)

## 主观评价（10 分制）

| 维度 | Max | Ultra |
|---|---:|---:|
| 视觉冲击力 | 9.0 | 8.7 |
| 美术氛围 | 9.1 | 8.8 |
| UI 创意 | 8.2 | 8.8 |
| 信息层级 | 8.4 | 9.1 |
| 战斗可读性 | 8.5 | 9.2 |
| 交互完整度 | 8.7 | 9.1 |
| 商业游戏完成感 | 8.6 | 9.0 |
| 等权平均 | 8.64 | 8.96 |

## 截图

### Max
![Max](max1440.png)

### Ultra
![Ultra](ultra1440.png)

## 复现

使用装有 Edge、Node.js 和 Python 3 的 Windows 环境。在副本中执行，测试会重写截图。脚本输出状态供人工核对。

~~~powershell
npm install --no-save playwright
node test.cjs max ultra
node verify.cjs max ultra
~~~

如需重新生成，请在独立副本中使用已登录且支持两档的 Codex CLI。以下命令会调用 OpenAI 渠道并消耗额度，覆盖副本中的游戏和日志。重新运行时应独立计价，首页文字与评分仅对应本次原始样本。新日志可能包含本机信息，发布前请脱敏。

~~~powershell
python assets.py
python run.py max
python run.py ultra
python report.py
~~~
