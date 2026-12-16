<h1 align="center">Defrag</h1>

<p align="center">
  <a href="README.md">简体中文</a>
  &nbsp;·&nbsp;
  <strong>繁體中文</strong>
  &nbsp;·&nbsp;
  <a href="README.en.md">English</a>
  &nbsp;·&nbsp;
  <a href="README.ja.md">日本語</a>
  &nbsp;·&nbsp;
  <a href="README.ko.md">한국어</a>
</p>

<p align="center">
  <strong>你每天都在問 AI 問題，一定也曾好奇過「它到底有多了解我？」</strong>
</p>
<p align="center">
  <a href="skills/defrag/SKILL.md"><img src="https://img.shields.io/badge/Agent%20Skills-SKILL.md-16796F" alt="Agent Skills · SKILL.md"></a>
  <a href="skills/defrag/SKILL.md"><img src="https://img.shields.io/badge/dynamic/regex?url=https%3A%2F%2Fraw.githubusercontent.com%2FStarryJia%2Fdefrag%2Fmain%2Fskills%2Fdefrag%2FSKILL.md&amp;search=%5E%5Cs%2Aversion%3A%5Cs%2A%5B%22%27%5D%3F%28%5B0-9%5D%5B0-9A-Za-z.%2B-%5D%2A%29&amp;flags=m&amp;replace=v%241&amp;label=%E7%9B%AE%E5%89%8D%E7%89%88%E6%9C%AC&amp;color=16796F" alt="Defrag 目前版本"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-16796F" alt="MIT 授權條款"></a>
</p>
<p align="center">
  <a href="#快速開始"><strong>快速開始</strong></a>
  &nbsp;·&nbsp;
  <a href="#手動安裝"><strong>手動安裝</strong></a>
  &nbsp;·&nbsp;
  <a href="#隱私與界線"><strong>隱私與界線</strong></a>
</p>

---

> **厭倦了千篇一律的性格測驗？**
> 你說過的話、在意的事、情緒起伏和做過的決定，或許比幾十道選擇題的答案更能說明你是個怎樣的人。

對大型語言模型而言，每個字詞都帶有各自的含義與情感。你平常寫下的文字，早已悄悄記錄了你的習慣、潛意識、思考慣性，甚至個性。

試試 **Defrag** 吧。只要一句提示詞，它就能把散落各處的線索拼湊起來，讓你看見自己未曾留意的一面。它會從字裡行間找出你的個人特色，分析你的**提問方式、決策傾向與隱藏的思考模式**。

### Defrag 能為你做什麼

Defrag 是一款供人工智慧（AI）助理使用的技能。它從旁觀者的角度分析你的對話和文字紀錄，幫你理解自己的選擇，看清困擾你的問題出在哪裡。

| 能力 | 說明 |
| --- | --- |
| **看見盲點** | 對照你對自己的看法和你在不同處境下做的選擇，指出你容易忽略的行為習慣，以及這些習慣帶來的好處和代價。 |
| **跳出同溫層** | 追溯資訊來源，核對看似一致的說法是否各有獨立的依據，找出可能改變你判斷的事實和反例。 |
| **Spark · 靈感** | 從看似無關的經歷中找出你未曾察覺的關聯，幫你換個角度看眼前的困惑。你想深入聊聊時，Defrag 會順著這些發現，陪你探索適合自己的發展方向。 |
| **推測性格類型** | 當你主動詢問邁爾斯–布里格斯性格類型（MBTI）時，若資料充足，Defrag 會推測你最可能的類型，並說明判斷依據。 |
| **客製化頭像** | 推測完成後，Defrag 會問你是否需要[專屬頭像](skills/defrag/references/icon.md)。你也可以直接指定類型。經你授權，助理會參考 [16Personalities 官方網站](https://www.16personalities.com/tw/性格類型)上對應的角色，將你的個人經歷融入畫面，無須提供原圖。 |

> [!NOTE]
> **預設分析範圍**
> Defrag 只會在你明確授權後，搜尋並分析這台裝置上的 AI 助理對話，**不會**主動擷取社群平台上的私人聊天紀錄。
>
> 想讓分析更全面，你也可以先移除個人隱私資訊，再把聊天紀錄、個人筆記等資料交給 Defrag。

---

## 快速開始

把這段提示詞傳給你常用的助理，它會自動安裝 Defrag，並在你授權的範圍內，尋找你在這台裝置上與其他助理的對話。

```text
幫我裝一下 Defrag（https://github.com/StarryJia/defrag），
先看看這台電腦上裝了哪些 AI 助理，等我選好並確認後，再翻翻我跟它們的聊天紀錄。
說說你眼中的我是什麼樣的人，尤其是那些你早就看出來、我自己卻還沒發現的地方。
```

如果技能安裝失敗，可以把 [Defrag 主指令](skills/defrag/SKILL.md)的內容貼到對話裡。

> **給負責安裝的助理**
>
> 請依照主指令安裝完整的 `skills/defrag/` 目錄。使用者只要求安裝時，裝好就停。如果同時要求分析，請在目前的對話中繼續。若環境為唯讀，請說明這次只能暫時使用已獲授權的資料。

---

## 手動安裝

若使用 Codex，請透過 Node.js 隨附的 `npx` 執行 [skills 安裝工具](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)。

```sh
npx skills add StarryJia/defrag --skill defrag -a codex -g -y
```

| 情境 | 操作方式 |
| --- | --- |
| **其他助理** | 依照[支援清單](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)替換指令中的 `codex`。TRAE 中國大陸版用 `trae-cn`，ZCode 用 `zcode`。 |
| **WorkBuddy** | 在[技能面板](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)選擇「新增技能 → 上傳技能」（簡體中文介面為「添加技能 → 上传技能」）。 |
| **從舊版升級** | 確認新版可用後，即可停用 `defrag-import`、`defrag-soul` 和 `defrag-mbti`。原有的檔案無須搬移。 |
| **本機安裝** | 將整個 `skills/defrag/` 目錄複製到助理的技能目錄，或在專案根目錄執行下方指令。 |

```sh
npx skills add ./skills/defrag -a codex -g -y
```

---

## 隱私與界線

| 項目 | 說明 |
| --- | --- |
| **讀取範圍** | 只有在你明確要求查閱歷史紀錄時，助理才會在授權範圍內[搜尋本機對話](skills/defrag/references/discovery.md)。可讀取的內容取決於裝置、版本與權限。Defrag 不會存取助理的長期記憶。 |
| **分享資料** | 你可以提供已移除隱私資訊的[聊天截圖、匯出檔案、個人筆記或日記](skills/defrag/references/import.md)，也可以直接提供個人部落格連結。上傳的內容會由你使用的語言模型處理，請只分享你有權提供的內容。 |
| **儲存個人檔案** | 預設不建立檔案。只有在你明確要求儲存時，Defrag 才會將[個人檔案](skills/defrag/references/profile.md)存到預設的 `~/.defrag/` 目錄。你也可以透過環境變數 `DEFRAG_HOME` 指定其他絕對路徑。 |

---

## 開放原始碼授權

本專案採用 [MIT 授權條款](LICENSE)。
