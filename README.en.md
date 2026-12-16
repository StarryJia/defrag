<h1 align="center">Defrag</h1>

<p align="center">
  <a href="README.md">简体中文</a>
  &nbsp;·&nbsp;
  <a href="README.zh-Hant.md">繁體中文</a>
  &nbsp;·&nbsp;
  <strong>English</strong>
  &nbsp;·&nbsp;
  <a href="README.ja.md">日本語</a>
  &nbsp;·&nbsp;
  <a href="README.ko.md">한국어</a>
</p>

<p align="center">
  <strong>You ask AI questions every day. Have you ever wondered how well it knows you?</strong>
</p>
<p align="center">
  <a href="skills/defrag/SKILL.md"><img src="https://img.shields.io/badge/Agent%20Skills-SKILL.md-16796F" alt="Agent Skills · SKILL.md"></a>
  <a href="skills/defrag/SKILL.md"><img src="https://img.shields.io/badge/dynamic/regex?url=https%3A%2F%2Fraw.githubusercontent.com%2FStarryJia%2Fdefrag%2Fmain%2Fskills%2Fdefrag%2FSKILL.md&amp;search=%5E%5Cs%2Aversion%3A%5Cs%2A%5B%22%27%5D%3F%28%5B0-9%5D%5B0-9A-Za-z.%2B-%5D%2A%29&amp;flags=m&amp;replace=v%241&amp;label=Version&amp;color=16796F" alt="Defrag Version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-16796F" alt="MIT License"></a>
</p>
<p align="center">
  <a href="#quick-start"><strong>Quick start</strong></a>
  &nbsp;·&nbsp;
  <a href="#manual-installation"><strong>Manual installation</strong></a>
  &nbsp;·&nbsp;
  <a href="#privacy-and-limits"><strong>Privacy and limits</strong></a>
</p>

---

> **Tired of answering the same personality questions over and over?**
> What you say, what you notice, how you feel, and the decisions you make may say more about you than dozens of multiple-choice answers.

A language model can pick up on meaning and emotion in the words you choose. Over time, your everyday writing leaves traces of your habits, unconscious assumptions, and personality.

Give **Defrag** a try. With one prompt, it pieces together clues scattered across your conversations. It looks at **how you ask questions, what guides your decisions, and which patterns of thought you keep coming back to**. You might recognize a side of yourself you hadn't noticed before.

### What Defrag can do for you

Defrag is a skill for artificial intelligence (AI) assistants. It takes an outside look at your conversations and writing to help you understand your choices and get to the root of what's bothering you.

| Capability | How it works |
| --- | --- |
| **See your blind spots** | Defrag compares how you describe yourself with the choices you make in different situations. It points out habits you may overlook, where they help, and what they cost you. |
| **Break out of your filter bubble** | Defrag traces claims back to their sources, checks whether apparent agreement rests on independent evidence, and looks for facts and counterexamples that could change your mind. |
| **Spark** | Defrag spots connections you may have missed between seemingly unrelated experiences and shares them as they emerge. If you'd like to explore further, it can help you see a problem in a new light and find a direction that suits you. |
| **Explore your personality type** | If you ask about your Myers–Briggs Type Indicator (MBTI) type and there's enough evidence, Defrag suggests the most likely fit and explains why. |
| **Create a custom avatar** | After suggesting a type, Defrag asks if you'd like a [personalized avatar](skills/defrag/references/icon.md). You can also specify a type yourself. With your permission, the assistant uses the corresponding [16Personalities character](https://www.16personalities.com/personality-types) as a reference and weaves details from your life into the illustration. You don't need to supply an image. |

> [!NOTE]
> **What Defrag can access by default**
> Defrag needs your explicit permission to find and analyze conversations with AI assistants on this device. It **never fetches private messages from social platforms on its own**.
>
> For a fuller picture, you can share chat logs, personal notes, or other writing after removing private details.

---

## Quick start

Send this prompt to your usual assistant. It will install Defrag and look for conversations with other assistants on this device within the scope you authorize.

```text
Install Defrag for me (https://github.com/StarryJia/defrag).
First, show me which AI assistants are installed on this computer.
Wait for me to confirm which ones to include before reading my chats with them.
Tell me how I come across to you, especially anything you've noticed about me that I haven't picked up on yet.
```

If installation fails, paste the contents of [Defrag's main instructions](skills/defrag/SKILL.md) into the chat.

> **For the assistant installing Defrag**
>
> Follow the main instructions and install the entire `skills/defrag/` directory. If the user only asked for installation, stop there. If they also requested an analysis, continue in the same conversation. In a read-only environment, explain that you can use the authorized material only for this session.

---

## Manual installation

For Codex, run the [skills installer](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) with `npx`, which comes with Node.js.

```sh
npx skills add StarryJia/defrag --skill defrag -a codex -g -y
```

| Scenario | What to do |
| --- | --- |
| **Other assistants** | Replace `codex` with the identifier in the [list of supported assistants](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Use `trae-cn` for the mainland China edition of TRAE and `zcode` for ZCode. |
| **WorkBuddy** | In the [Skills panel](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market), select **Add skill → Upload skill** (添加技能 → 上传技能). |
| **Upgrading** | Once you've confirmed the new version works, you can disable `defrag-import`, `defrag-soul`, and `defrag-mbti`. Your existing profiles need no migration. |
| **Local installation** | Copy the entire `skills/defrag/` directory into your assistant's skills directory, or run the command below from the repository root. |

```sh
npx skills add ./skills/defrag -a codex -g -y
```

---

## Privacy and limits

| Topic | Details |
| --- | --- |
| **Access to chat history** | The assistant [looks for local conversations](skills/defrag/references/discovery.md) only when you explicitly ask it to review your history, and only within the scope you authorize. Access depends on your device, software version, and permissions. Defrag does not access your assistant's long-term memory. |
| **Materials you share** | You can share [chat screenshots, exported files, notes, or journal entries](skills/defrag/references/import.md) after removing private details. You can also share a link to your blog. The language model you use processes uploaded content. Share only material you have the right to provide. |
| **Saved profiles** | Defrag creates a [profile](skills/defrag/references/profile.md) only when you explicitly ask it to save one. The default location is `~/.defrag/`. To use a different location, set the `DEFRAG_HOME` environment variable to an absolute path. |

---

## License

Defrag is available under the [MIT License](LICENSE).
