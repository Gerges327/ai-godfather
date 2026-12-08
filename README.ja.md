<p align="center">
  <img src="assets/banner.png" alt="AI Godfather: やりたいことを伝えれば、設定をすべて選んで、最後まで道案内します" width="100%">
</p>

<p align="center">
  <a href="https://github.com/Gerges327/ai-godfather/actions/workflows/check.yml"><img alt="Checks" src="https://github.com/Gerges327/ai-godfather/actions/workflows/check.yml/badge.svg"></a>
  <a href="https://github.com/Gerges327/ai-godfather/releases/latest"><img alt="Release" src="https://img.shields.io/github/v/release/Gerges327/ai-godfather?color=deb15c"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-4ade80"></a>
  <img alt="Works in Chat, Cowork and Claude Code" src="https://img.shields.io/badge/works%20in-Chat%20%C2%B7%20Cowork%20%C2%B7%20Claude%20Code-a78bfa">
  <img alt="Any language" src="https://img.shields.io/badge/language-any%20%C2%B7%20Arabic%20first-f5f1ec">
</p>

<p align="center">
  <b>AI は初めて？やりたいことを伝えるだけ。AI Godfather が設定を選び、一歩ずつあなたと一緒に作業を進め、チャットの外で手続きが必要なときには「どこへ行けばいいか」まではっきり案内します。仕事が終わるまで。</b><br>
  無料・オープンソース。どんな言語でも。使用量の上限はできるだけ少なく。
</p>

<p align="center">
  <a href="#1分でインストール">インストール</a> ·
  <a href="#できること">できること</a> ·
  <a href="#使用量バーと-lean-claude-code">使用量バー &amp; Lean</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="README.md">English</a> ·
  <a href="README.ar.md">العربي</a>
</p>

---

## 1分でインストール

**インストールは1回だけ。チャット、Cowork、Claude Code のどこでも使えます。**

1. claude.ai または Claude デスクトップアプリで [**Customize > Plugins**](https://claude.ai/customize/plugins) を開きます。
2. **Add > Add marketplace** をクリックして、`Gerges327/ai-godfather` と入力します。
3. **AI Godfather** を追加し、marketplace の **Sync automatically** をオンにすれば、常に最新版が届きます。

**使うときは名前を呼びます。** ほかのチャットには干渉しません:
- Web とデスクトップ: `/ai-godfather` と入力して選び、そのあとにやりたいことを入力します。
- スマホ（`/` メニューがない場合）: メッセージを **AI Godfather** で始めます。例: *「AI Godfather、履歴書を書くのを手伝って」*。

アカウントに保存されるので、アプリごとにインストールし直す必要はありません（[プラグインの仕組み](https://claude.com/docs/plugins/overview)）。

| 場所 | 得られるもの |
|---|---|
| **Chat**（Web、デスクトップ、モバイル） | コーチ |
| **Cowork** | コーチ |
| **Claude Code**（ターミナル、デスクトップの Code タブ、VS Code） | コーチ。**AI Godfather Bar** も追加すると、リアルタイムの使用量バー、ワンタップのヒントチップ、トークンを節約する Lean が使えます |

バーと Lean は別プラグインの **AI Godfather Bar** です。これは Claude Code の mod で、描画するのは Claude Code だけですし、チャットは hooks を無視します（[プラットフォームごとの対応](https://claude.com/docs/plugins/platform-support)）。コーチを hooks に頼らない仕組みにしておくことで、どこで読み込まれても勝手に無効化されることはありません。Claude Code では: `/plugin install ai-godfather-bar --marketplace Gerges327/ai-godfather`。claude.ai で使用量バーを使いたい場合は、[ブラウザ拡張](#claudeai-での使用量バー-chrome-edge)を追加してください。

### アップデート

再インストール不要で、新バージョンがそのまま届きます:
- **claude.ai から追加した場合（推奨）:** Customize > Plugins でこの marketplace の **Sync automatically** を一度オンにするか、**Check for updates** を押します。Claude Code は次回の起動時に新バージョンを取り込みます。
- **Claude Code に `/plugin` でインストールした場合:** サードパーティの marketplace はデフォルトでは自動更新されません。一度だけ設定しましょう: `/plugin` > **Marketplaces** > ai-godfather > **Enable auto-update**（[アップデートの仕組み](https://code.claude.com/docs/en/plugins/loading#when-auto-update-runs)）。

<details>
<summary><b>Claude Code しか使わない場合、または「Add marketplace」という項目がない場合</b></summary>

**Claude Code のみの場合:**

```
/plugin install ai-godfather --marketplace Gerges327/ai-godfather
/plugin install ai-godfather-bar --marketplace Gerges327/ai-godfather
```

1つ目がコーチ、2つ目が使用量バーと Lean です。確認して **Install for you** を選び、聞かれたら `/reload-plugins` と入力します。古い Claude Code では: `/plugin marketplace add Gerges327/ai-godfather` のあと、`/plugin install ai-godfather@ai-godfather` と `/plugin install ai-godfather-bar@ai-godfather` を実行します。バーと Lean には Claude Code 2.1.287 以上が必要です（`claude update`）。サードパーティの marketplace はデフォルトでは自動更新されないため、`/plugin` > **Marketplaces** > ai-godfather > **Enable auto-update** をオンにしてください。

**「Add marketplace」がない場合:** [最新リリース](https://github.com/Gerges327/ai-godfather/releases/latest)から `ai-godfather-plugin.zip` をダウンロードし、**Customize > Plugins > Add > Upload plugin** からアップロードします。

インストール方法はアカウントごとにどちらか一方にしてください。両方行うとコピーが2重になります。コーチは何かをインストールする前に、この重複をチェックします。

</details>

## 仕組み

```mermaid
flowchart TD
    A["🗣️ あなた: CVを作りたい"] --> B["🎩 コーチは必要なことだけ聞いて、設定を選ぶ"]
    B --> C{"このチャット内でできる？"}
    C -- "はい、たいていのこと" --> D["コーチがその場で作業する"]
    C -- "いいえ: ローカルファイル、コード、画像ツール" --> E["コーチが行き先と貼り付けるものを教える"]
    D --> F{"あなた: これでいい？"}
    E --> F
    F -- "✅ はい" --> G["次のステップ"]
    F -- "🔧 もう少し" --> D
    G --> H["🏁 完了: ファイル、ドキュメント、スライド"]
```

質問に1、2個答えて、考えを伝えます。コーチはチャットの中で作業を進め、すべての選択を1行の理由つきで代行し、作業を別の場所で行う必要があるときだけ、コピーするものを手渡します。

## できること

| あなたの一言 | AI Godfather |
|---|---|
| 「〇〇を作りたい: 履歴書、プレゼン資料、ロゴ、動画の台本、事業計画…」 | **一緒に作る**: 質問は1つ。設定を選び、そのままチャット内で作業を進め、一歩ごとにあなたに確認しながら完成まで進みます。複数日にかかる目標は進捗カードが作られ、あとで続きから再開できます |
| 「どこまで話したっけ？」 | **続きから**: 進捗カードの、まさに次のステップから再開します |
| 「Claude って画像や動画を作れる？」 | **できる？**: 明快なイエスかノー、そして最善の方法か、最良の代替案 |
| 「Chat、Cowork、Code のどれ？どのモデル？」 | **クイック選択**: 理由つきで1つの答えを。何をタップするか、いつ乗り換えるかも一緒に |
| 「…のためのプロンプトを書いて」 | **プロンプトコーチ**: そのまま貼り付けられる形で。[Anthropic のプロンプトガイド](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/be-clear-and-direct)に基づきます |
| 「この答え、合ってる？」 | **答えのチェック**: 何を確認すべきかを、[Anthropic のガイド](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)のプロンプトとともに |
| 「返答が思っていたのと違う」 | **軌道修正**: そのまま使えるフォローアップと、編集・再試行・やり直しのどれが良いか |
| 「大きな目標があるの」 | **計画**: ステップをあなたと Claude に振り分けます（[AI Fluency](https://www.anthropic.com/ai-fluency/overview)） |
| 「Claude Code を教えて」 | **Claude Code メンター**: インストールからプロ向けのプロンプトまで、一度に1ステージ（[ベストプラクティス](https://code.claude.com/docs/en/best-practices)） |
| 「なんでこんなにすぐ上限が来るの？」 | **チェックアップ**: 原因のトップ3と、最初に手を打つべき3つの対策 |
| 「このチャット、長くなってきた」 | **リフレッシュ**: 新しいチャットに貼り付ける短い引き継ぎメモ |
| 「これを共有しても安全？」 | **安全に使う**: プライバシー設定、incognito、コネクタ、リスクの高い話題 |

**すぐ使える 16 のプラン:** 履歴書 · 勉強 · SNS コンテンツ · メール · 資料 · 表計算 · 小さなビジネス · アプリやサイト · プレゼン · ロゴやポスター · 動画の台本 · 翻訳 · 面接対策 · 子どもの宿題（保護者向け） · 事業計画 · 言語学習。

**出典つき、推測なし:** すべてのヒントは公式の Claude ドキュメントに遡れます（[出典一覧](plugins/ai-godfather/skills/ai-godfather/references/sources.md)）。出典のないヒントは CI が跳ね除けます。「80% 節約」のようなでっち上げの数字はありません。

## 使用量バーと Lean (Claude Code)

<p align="center"><img src="assets/usage-band.png" alt="Claude Code のプロンプト欄の上に表示される使用量バーのレイアウト: 5時間と週次のバー、コンテキスト、キャッシュの残り時間、ヒントチップ" width="100%"></p>

- **常に画面に表示:** 5時間と週次の上限とリセット時刻、コンテキストの消費具合、キャッシュが温かいままの時間。60% 未満は緑、85% 未満は黄、それ以上は赤。
- **💡 ヒント:** ワンタップで、すぐ使えるプロンプトが入力欄に入ります。Enter を押すまで送信はされません。80% を超えると「リフレッシュ」のチップが自動で開きます。
- **Lean** は、使用量が本当に溜まる場所に効きます。単に文章を短くするだけではありません（そっけない「ケイブマン」風の返答は、実際のタスクで出力トークンを約 8.5% 削減しました。[JetBrains](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/)）:

| レイヤー | Lean のすること | 出典 |
|---|---|---|
| コンテキスト | 履歴をメッセージごとに再送している場合、大きくなってきたら `▶ /compact` チップを表示 | [コスト](https://code.claude.com/docs/en/costs) |
| キャッシュ | `/model` の切り替えで温かいキャッシュが捨てられる前に警告（auto では確認） | [プロンプトキャッシング](https://code.claude.com/docs/en/prompt-caching) |
| 努力レベル | 日常的な作業なのに `max`/`xhigh` がつけっぱなしのとき、`▶ /effort medium` チップを表示 | [ベストプラクティス](https://code.claude.com/docs/en/best-practices) |
| 大きな出力 | auto モードは巨大なコマンド出力を切り詰め、エラーは残し、完全なコピーを保存 | [Hooks](https://code.claude.com/docs/en/hooks) |
| 測定 | `python3 scripts/lean.py ab` で、Lean ありとなしのコストを比較。合否チェック付き | [ヘッドレス](https://code.claude.com/docs/en/headless) |

`/lean suggest`（デフォルト: ヒントのみ） · `/lean auto`（切り詰めと確認も行う） · `/lean off` · `/meter` でバーを非表示。ヒントは Claude Code のインターフェースに描画されるだけで、Claude は決して読みません。つまりトークン消費はゼロです。

### claude.ai での使用量バー (Chrome, Edge)

1. [最新リリース](https://github.com/Gerges327/ai-godfather/releases/latest)から `usage-bar-extension.zip` をダウンロードして展開します。
2. `chrome://extensions`（または `edge://extensions`）を開き、**Developer mode** をオンにします。
3. **Load unpacked** をクリックし、フォルダを選んでから claude.ai を開きます。

あなた自身のセッションで、Settings > Usage と同じ数字を読み取るだけです。ブラウザの外に何かが送信されることはありません。Chrome は Chrome ウェブストアからならワンクリックでインストールできます（[出典](https://developer.chrome.com/docs/extensions/how-to/distribute)）。ストアに掲載されるまでの間は、Load unpacked がその方法です。スマホ: コミュニティのウィジェットアプリは[こちら](plugins/ai-godfather/skills/ai-godfather/references/usage-bar.md#phone-home-screen-widgets-third-party)に一覧があります。

<details>
<summary><b>さらに: デスクトップウィジェット、スマホのアラート、クラシックなステータスライン</b></summary>

- **デスクトップウィジェット:** `python3 plugins/ai-godfather-bar/scripts/usage_widget.py` で、常に手前に表示される小さなボックスが出ます。プラグインが `~/.claude/ai-godfather/latest.json` に保存する数字で動きます。
- **スマホでの 50/80/95% アラート:** `~/.claude/ai-godfather/config.json` に `{"ntfy_topic": "your-long-random-topic"}` を書くか、拡張機能のオプションで設定し、無料の [ntfy](https://ntfy.sh) アプリで購読してください。
- **古い Claude Code:** `python3 plugins/ai-godfather-bar/scripts/install_statusline.py` でクラシックなステータスラインが、`python3 plugins/ai-godfather-bar/scripts/lean.py install` で Lean がクラシックな hooks として追加されます。

</details>

## 試してみる

> /ai-godfather Claude は初心者です。履歴書を書きたいのですが、何から始めればいいですか？

> AI Godfather، عايز أعمل لوجو لمحل الحلويات بتاعي

> /ai-godfather Claude Code を教えて。ターミナルは使ったことがありません。

他の例: [tests/scenarios.md](tests/scenarios.md)（33 シナリオ。`python3 scripts/run_evals.py` で自動実行されます）。

## FAQ

<details>
<summary><b>使用量は余分にかかりますか？</b></summary>

セッションあたり約 130 トークン（スキルの説明文の分。Claude Code 自身の `claude plugin details` による数値）です。コーチは、より長い指示文を実際に使うときにだけ読み込み、返答も短めに保ちます。バーと Lean のヒントは一切かかりません。Claude はそれらを見ないからです。
</details>

<details>
<summary><b>データはどこかに送られますか？</b></summary>

いいえ。すべてあなたの Claude アプリ、Claude Code、ブラウザの中で動きます。唯一のネットワーク通信はオプションの ntfy スマホアラートで、しかもトピックを設定した場合に限られます。[SECURITY.md](SECURITY.md) を参照してください。
</details>

<details>
<summary><b>Anthropic 製ですか？</b></summary>

いいえ。Anthropic の公開ドキュメントを土台にした、無料のコミュニティプロジェクトです。
</details>

<details>
<summary><b>古い情報や誤りを見つけたら。</b></summary>

Claude は頻繁に変わります。変更を示す公式ドキュメントへのリンクを添えて [issue](https://github.com/Gerges327/ai-godfather/issues/new/choose) を開いてください。
</details>

## コントリビュート

コードを書く必要はありません。[good first issue](https://github.com/Gerges327/ai-godfather/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) を選んで、[10分でできる初めてのコントリビュート](docs/first-contribution.md)に従うだけ。すべてブラウザで完結します。翻訳、あなたのデバイスからのテストレポート、新しいプラン、出典つきのヒントが特にありがたい貢献です。詳しくは [CONTRIBUTING.md](CONTRIBUTING.md)。

## このプロジェクトについて

[Gerges](https://github.com/Gerges327)（アラビア語で Claude の使い方を教えている人）が作っています。コミュニティプロジェクトであり、Anthropic とは提携していません。[MIT](LICENSE) · [変更履歴](CHANGELOG.md)
