<h1 align="center">Defrag</h1>

<p align="center">
  <a href="README.md">简体中文</a>
  &nbsp;·&nbsp;
  <a href="README.zh-Hant.md">繁體中文</a>
  &nbsp;·&nbsp;
  <a href="README.en.md">English</a>
  &nbsp;·&nbsp;
  <strong>日本語</strong>
  &nbsp;·&nbsp;
  <a href="README.ko.md">한국어</a>
</p>

<p align="center">
  <strong>毎日 AI に質問していると、ふと「私のことをどこまでわかっているんだろう」と思うことはありませんか？</strong>
</p>
<p align="center">
  <a href="skills/defrag/SKILL.md"><img src="https://img.shields.io/badge/Agent%20Skills-SKILL.md-16796F" alt="Agent Skills · SKILL.md"></a>
  <a href="skills/defrag/SKILL.md"><img src="https://img.shields.io/badge/dynamic/regex?url=https%3A%2F%2Fraw.githubusercontent.com%2FStarryJia%2Fdefrag%2Fmain%2Fskills%2Fdefrag%2FSKILL.md&amp;search=%5E%5Cs%2Aversion%3A%5Cs%2A%5B%22%27%5D%3F%28%5B0-9%5D%5B0-9A-Za-z.%2B-%5D%2A%29&amp;flags=m&amp;replace=v%241&amp;label=%E3%83%90%E3%83%BC%E3%82%B8%E3%83%A7%E3%83%B3&amp;color=16796F" alt="Defrag バージョン"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-16796F" alt="MIT ライセンス"></a>
</p>
<p align="center">
  <a href="#クイックスタート"><strong>クイックスタート</strong></a>
  &nbsp;·&nbsp;
  <a href="#手動インストール"><strong>手動インストール</strong></a>
  &nbsp;·&nbsp;
  <a href="#プライバシーと利用範囲"><strong>プライバシーと利用範囲</strong></a>
</p>

---

> **似たような性格診断の質問に答えるのに、飽きていませんか？**
> 普段の言葉や、何に目を留め、どう感じ、どんな決断をしたか。そこには、何十問もの選択式の質問に答えるよりも、あなたらしさがよく表れているかもしれません。

大規模言語モデルは、言葉の一つひとつから意味や感情を読み取ります。日々の何気ない文章にも、あなたの習慣や無意識の思い込み、考え方の癖、さらには性格まで表れています。

**Defrag** を試してみてください。ひと言頼むだけで、会話のあちこちに散らばった手がかりをつなぎ合わせ、**質問の仕方や判断の傾向、自分では気づきにくい思考のパターン**を読み解きます。自分でも知らなかった一面が見えてくるかもしれません。

### Defrag でできること

Defrag は人工知能（AI）アシスタント向けのスキルです。第三者の視点から会話や文章を読み解き、あなたがそう決めた理由や、今抱えている悩みの核心を探ります。

| 機能 | 内容 |
| --- | --- |
| **盲点に気づく** | あなたの自己認識と、さまざまな場面で実際に選んだ行動を照らし合わせます。見過ごしがちな習慣や、それが役に立つ場面と裏目に出る場面を指摘します。 |
| **情報の偏りを見抜く** | 情報源をたどり、同じ結論に見える複数の主張にそれぞれ独立した根拠があるかを確かめます。判断を変えるきっかけになりそうな事実や反例も探します。 |
| **Spark · ひらめき** | 一見関係のない経験の間に、あなたが気づいていなかったつながりを見つけ、今の悩みを別の角度から捉えるきっかけを届けます。もっと話したくなったら、そこからあなたに合った道を一緒に探ります。 |
| **性格タイプを推測する** | マイヤーズ・ブリッグス・タイプ指標（MBTI）について尋ねると、判断材料が十分にある場合に、最も当てはまりそうなタイプとその理由を伝えます。 |
| **オリジナルのアイコンを作る** | タイプを推測した後、[専用のアイコン](skills/defrag/references/icon.md)を作るかどうかを確認します。タイプを自分で指定することもできます。許可を得たうえで、[16Personalities 公式サイト](https://www.16personalities.com/ja/性格タイプ)の該当するキャラクターを参考に、あなたの経験を織り込んだイラストを描きます。元画像の用意は不要です。 |

> [!NOTE]
> **分析の対象範囲**
> Defrag がこの端末上で AI アシスタントとの会話を探して分析するのは、あなたが明示的に許可した場合だけです。ソーシャルメディア上の個人的なメッセージを**勝手に取得することはありません**。
>
> より多くの側面から分析してほしい場合は、個人情報を取り除いたチャット履歴やメモなどを渡すこともできます。

---

## クイックスタート

普段使っているアシスタントに次のメッセージを送ってください。アシスタントが Defrag をインストールし、あなたが許可した範囲で、この端末にある他のアシスタントとの会話を探します。

```text
Defrag（https://github.com/StarryJia/defrag）をインストールして。
まず、このパソコンにどの AI アシスタントが入っているか教えて。
どのアシスタントとの会話を読むかは私が選ぶから、それまで履歴は開かないでね。
選んだ会話を振り返って、あなたの目に私がどんな人に映っているか教えて。特に、あなたには前から見えていて、私自身はまだ気づいていないところが知りたい。
```

インストールに失敗した場合は、[Defrag のメイン指示書](skills/defrag/SKILL.md)の内容をチャットに貼り付けてください。

> **インストールを担当するアシスタントへ**
>
> メイン指示書に従い、`skills/defrag/` ディレクトリ全体をインストールしてください。依頼がインストールだけなら、完了した時点で終了します。分析も依頼された場合は、同じ会話で続けてください。読み取り専用の環境では、許可された資料を今回の会話でのみ一時的に使用することを伝えてください。

---

## 手動インストール

Codex では、Node.js に付属する `npx` で [skills インストーラー](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)を実行します。

```sh
npx skills add StarryJia/defrag --skill defrag -a codex -g -y
```

| 利用場面 | 手順 |
| --- | --- |
| **他のアシスタント** | [対応一覧](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)を参照して、コマンドの `codex` を置き換えます。中国本土版の TRAE には `trae-cn`、ZCode には `zcode` を使います。 |
| **WorkBuddy** | [スキルパネル](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)で「スキルを追加 → スキルをアップロード」（中国語表示では「添加技能 → 上传技能」）を選びます。 |
| **旧版からの移行** | 新版の動作を確認したら、`defrag-import`、`defrag-soul`、`defrag-mbti` を無効にできます。既存のプロフィールを移行する必要はありません。 |
| **ローカルインストール** | `skills/defrag/` ディレクトリを丸ごとアシスタントのスキルディレクトリにコピーするか、リポジトリのルートで次のコマンドを実行します。 |

```sh
npx skills add ./skills/defrag -a codex -g -y
```

---

## プライバシーと利用範囲

| 項目 | 内容 |
| --- | --- |
| **読み取り範囲** | 履歴の確認を明示的に依頼した場合に限り、アシスタントは許可された範囲で[端末内の会話を探します](skills/defrag/references/discovery.md)。読み取れる内容は端末、バージョン、アクセス権限によって異なります。Defrag はアシスタントの長期記憶を参照しません。 |
| **資料の共有** | 個人情報を取り除いた[チャットのスクリーンショット、エクスポートしたファイル、メモ、日記](skills/defrag/references/import.md)や、個人ブログのリンクを共有できます。アップロードした内容は、利用中の言語モデルが処理します。共有する権利のある資料だけをお送りください。 |
| **プロフィールの保存** | [プロフィール](skills/defrag/references/profile.md)の作成と保存は、明示的に依頼した場合に限ります。既定の保存先は `~/.defrag/` です。変更するには、環境変数 `DEFRAG_HOME` に絶対パスを指定してください。 |

---

## ライセンス

Defrag は [MIT ライセンス](LICENSE)のもとで公開されています。
