<h1 align="center">Defrag</h1>

<p align="center">
  <strong>简体中文</strong>
  &nbsp;·&nbsp;
  <a href="README.zh-Hant.md">繁體中文</a>
  &nbsp;·&nbsp;
  <a href="README.en.md">English</a>
  &nbsp;·&nbsp;
  <a href="README.ja.md">日本語</a>
  &nbsp;·&nbsp;
  <a href="README.ko.md">한국어</a>
</p>

<p align="center">
  <strong>你每天都在问 AI 问题，肯定也在某个瞬间想过「它到底有多了解我？」</strong>
</p>
<p align="center">
  <a href="skills/defrag/SKILL.md"><img src="https://img.shields.io/badge/Agent%20Skills-SKILL.md-16796F" alt="Agent Skills · SKILL.md"></a>
  <a href="skills/defrag/SKILL.md"><img src="https://img.shields.io/badge/dynamic/regex?url=https%3A%2F%2Fraw.githubusercontent.com%2FStarryJia%2Fdefrag%2Fmain%2Fskills%2Fdefrag%2FSKILL.md&amp;search=%5E%5Cs%2Aversion%3A%5Cs%2A%5B%22%27%5D%3F%28%5B0-9%5D%5B0-9A-Za-z.%2B-%5D%2A%29&amp;flags=m&amp;replace=v%241&amp;label=%E5%BD%93%E5%89%8D%E7%89%88%E6%9C%AC&amp;color=16796F" alt="Defrag 当前版本"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-16796F" alt="麻省理工学院许可证"></a>
</p>
<p align="center">
  <a href="#快速开始"><strong>快速开始</strong></a>
  &nbsp;·&nbsp;
  <a href="#手动安装"><strong>手动安装</strong></a>
  &nbsp;·&nbsp;
  <a href="#隐私与边界"><strong>隐私与边界</strong></a>
</p>


---

> **厌倦了千篇一律的性格测试问卷？**
> 你说过的话、关注的重点、你的情绪、做出的决定，或许比几十道选择题的答案更能说明你是个怎样的人。

对大模型而言，每一个字、每一个词，都带着各自的含义与情感。你的习惯、潜意识、思维惯性甚至性格，早已被你日常输出的内容悄悄记录下来。

来试试 **Defrag**吧，一句提示词就能把这些散落的信息碎片重新拼合，还原出一个可能连你自己都未曾察觉的真实画像。它会发掘包含你个人特色的数据，从字里行间分析你的**提问方式、决策倾向与隐藏的思维模式**。

### Defrag 能为你做什么

Defrag 是一款供人工智能（AI）助手使用的技能。它从旁观者的角度分析你的对话和文字记录，帮你理解自己的选择，看清困扰你的问题出在哪儿。

| 能力 | 说明 |
| --- | --- |
| **看见盲区** | 对照你对自己的评价和你在不同处境下做出的选择，指出容易被你忽略的行为习惯，以及这些习惯带来的好处和代价。 |
| **刺破信息茧房** | 追溯信息来源，核对看似一致的说法有没有独立依据，找出可能改变你判断的事实和反例。 |
| **Spark · 灵感** | 从看似无关的经历中发现你未曾察觉的联系，帮你换个角度看眼前的困惑。你愿意深聊时，Defrag 会顺着这些发现，陪你探索适合自己的发展方向。 |
| **性格推测** | 当你主动询问迈尔斯–布里格斯性格类型（MBTI）时，Defrag 会在材料充分的情况下给出最可能的类型，并说明判断依据。 |
| **定制形象** | 推测完成后，Defrag 会问你是否需要[专属头像](skills/defrag/references/icon.md)。你也可以直接指定类型。经你授权，助手会参考 [16Personalities 官网图鉴](https://www.16personalities.com/ch/类型描述)中对应的角色，把你的个人经历融入画面，无需提供原图。 |

> [!NOTE]
> **默认分析范围说明**
> Defrag 仅在你明确授权后查找并分析本机的智能体会话，**不会**主动抓取社交平台的私人聊天记录。
>
> 如果你希望得到更立体的分析，也可以主动将已去除个人隐私的聊天记录、个人笔记等内容交给 Defrag 分析。

---

## 快速开始

只需一句提示词，发给你常用的助手，它会自动安装 Defrag，并在授权范围内查找你在这台设备上与其他助手的对话：

```text
帮我装个 Defrag（https://github.com/StarryJia/defrag），
先看看我这台电脑上装了哪些 AI 助手，等我确认后，翻翻我跟它们的聊天记录。说说你眼中的我是什么样子的，尤其是那些你早就看出来了、我自己还没发现的。
```

如果安装skill失败，可以粘贴这个文件中的内容 [Defrag 主指令](skills/defrag/SKILL.md) 。

> **给执行安装的助手**：按主指令安装完整的 `skills/defrag/` 目录。用户只要求安装时，装好即停；若同时要求分析，在当前对话继续。环境只读时，说明本次仅临时使用获准的材料。

---

## 手动安装

以 Codex 为例，使用 Node.js 自带的 `npx` 运行 [skills 安装器](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)：

```sh
npx skills add StarryJia/defrag --skill defrag -a codex -g -y
```

| 场景 | 操作方式 |
| --- | --- |
| **其他助手** | 按[支持名单](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)替换命令中的 `codex`（例如：TRAE 国内版用 `trae-cn`，ZCode 用 `zcode`）。 |
| **WorkBuddy** | 在[技能面板](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)选择「添加技能 → 上传技能」。 |
| **旧版升级** | 确认新版可用后，可停用 `defrag-import`、`defrag-soul` 和 `defrag-mbti`，原有档案无需迁移。 |
| **本地安装** | 将 `skills/defrag/` 整个目录复制到助手的技能目录，或在仓库根目录运行下方命令。 |

```sh
npx skills add ./skills/defrag -a codex -g -y
```

---

## 隐私与边界

| 项目 | 说明 |
| --- | --- |
| **读取范围** | 仅在你明确要求翻阅历史时，助手才会在授权范围内[查找本机会话](skills/defrag/references/discovery.md)。可读内容取决于设备、版本与权限；Defrag 不调取助手的长期记忆。 |
| **分享材料** | 你可以主动提供去除隐私后的[聊天截图、导出文件、个人笔记或日记](skills/defrag/references/import.md)，也可以直接提供个人博客链接。上传内容由你使用的大模型处理，请只分享你有权提供的内容。 |
| **保存档案** | 默认不建档。仅在你明确要求保存时，[人物档案](skills/defrag/references/profile.md)会默认保存在 `~/.defrag/`，也可通过环境变量 `DEFRAG_HOME` 指定其他绝对路径。 |

---

## 开源许可

本项目采用 [麻省理工学院许可证（MIT）](LICENSE) 开源。
