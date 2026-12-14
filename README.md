# Defrag

**别再做那几十道选择题了。你平时怎么改主意、催进度、跟朋友约饭，聊天记录里都有。**

让常用的人工智能（AI）助手从旁观者的视角说说你，顺便猜一个最像你现在的迈尔斯–布里格斯性格类型（MBTI）。不用先填资料、起名字或建档。

## 复制这句话给你的助手

```text
帮我装个 Defrag（https://github.com/StarryJia/defrag），翻翻我跟各路 AI 的聊天记录，说说我这人到底啥样，尤其是那些你早就看出来了、我自己还没发现的，顺便猜猜我的 MBTI。
```

**给正在执行这句话的助手**　打开 [Defrag 主指令](skills/defrag/SKILL.md)。有安装请求时，用当前平台支持的方式安装完整的 `skills/defrag/`，然后在这次对话里继续分析。若当前环境只能读文件，直接按主指令使用可见材料，说明本次临时使用。只要求安装时，安装后就停。

这句话会请助手查找你在当前设备上可访问的个人助手会话。只想试一段，直接在聊了很久的窗口说「用 Defrag，只看这段对话」。手机上打不开仓库时，也可以把主指令全文粘进原来的对话。

## 哪一句让你想截图？

下面是一次虚构会话测试的节选。小禾跟两个助手聊过周末的安排。

> 上次露营，你投了石溪，大伙儿选了西坝，你就把行程改了。助手问要不要找拍照点，你先问了报名后能不能换人。那会儿还有两个人没排定周末的班。
>
> 这次看展，你说哪个展都行，买哪场倒是很有主意。下午场到当天中午都能换人，正好留一个早上给那两位家长找人带孩子。
>
> **你习惯自己提前做功课，好让别人可以晚一点做决定。**
>
> 就看你跟助手聊的这两件事，我押 **ISFJ**。

你可以接着问「那我什么时候也该替自己争一回？」或者「像我这样的人，在 AI 时代最容易靠什么吃饭，又最容易栽在哪儿？」

## 能给它看什么

- **助手会话**　能访问本机时，按授权范围[发现并读取历史](skills/defrag/references/discovery.md)。能读到哪些助手取决于设备、版本和权限。首版不调取智能体长期记忆。
- **你提供的材料**　聊天截图、导出文件、日记、备忘和公开发言都可以。识图、文件大小和可读格式取决于助手。[认不出群聊里哪位是你时](skills/defrag/references/import.md)，会列出候选人让你选。
- **你选择保存的档案**　默认只做这次分析。说「把这次评价存起来，叫小禾」才建档。以后说「接着小禾的档案聊」。默认位置为 `~/.defrag/`，可用 `DEFRAG_HOME` 指定绝对路径。[档案与留存](skills/defrag/references/profile.md)

Defrag 是一套给助手的指令。聊天和文件仍由你所用的平台处理。只分享本次愿意分析的内容，可以先用代号替换姓名。

## 把这次评价画出来

接着说「帮我画个小人」。沿用刚才的类型和你做过的事，保留 [16Personalities 原版角色](https://www.16personalities.com/ch/类型描述)的性别、外貌、服装和画风，通过动作、物件和场景体现个人特点。

请提供可用于改图的对应原图，或在安装后的技能目录内按类型放置，如 `assets/mbti/ISFJ.png`。本仓库不随包分发第三方原图。助手缺少参考图编辑能力时，会提供一段配合原图使用的提示词。[绘图与素材说明](skills/defrag/references/icon.md)

## 安装与升级

有完整仓库时，只需将 `skills/defrag/` 整个目录放入当前助手支持的技能目录。保留主文件、参考文件和许可证。也可用 Node.js 的软件包执行工具 `npx` 调用 [skills 安装器](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)。以下两种来源选其一，以 Codex 为例。

从本地仓库根目录安装当前版本，适合测试分支。

```sh
npx skills add ./skills/defrag -a codex -g -y
```

远端默认分支包含新版且有访问权限时，从 GitHub 安装。

```sh
npx skills add StarryJia/defrag --skill defrag -a codex -g -y
```

其他助手按[安装器支持名单](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)替换目标，如 TRAE 国内版用 `trae-cn`，ZCode 用 `zcode`。只安装到正在使用的助手。使用 WorkBuddy 导入本地包时，在[技能面板](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)选择「添加技能 → 上传技能」。

从旧版升级时，`defrag-import`、`defrag-soul` 和 `defrag-mbti` 的功能都归到 `defrag`。直接告诉它要分析、补材料、存档还是画图。确认新入口可用后，可在平台里停用旧技能。原有档案留在原处，无需迁移。

## 维护

技能使用与仓库一致的麻省理工学院许可证（MIT）。在仓库根目录用 Python 3.9 或更高版本运行静态检查和测试。检查覆盖技能入口、包内链接、档案字段和许可证。

```sh
python tools/check_skills.py
python -m unittest discover -s tests -v
```

验证自动安装时，新开对话只说「用 Defrag 分析这段对话」，核对助手是否直接加载了本地技能。验证历史读取时，只用隔离的测试账号。先在旧会话中留一句虚构的独特细节，再到新窗口发送入口句。对照访问记录和评价，确认助手确实读到了那条原文。
