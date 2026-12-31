# 検証スキル運用スペルブック（定型プロンプト集）

`msandroid/dstack` に収録されている [`create-verification-skill`](../skills/create-verification-skill/SKILL.md)・[`maintain-verification-skill`](../skills/maintain-verification-skill/SKILL.md)、および各リポジトリへ生成した固有スキル（`verify-<app>`）を日常開発で即座に呼び出すための定型プロンプト集です。

`【...】` の箇所を対象リポジトリに合わせて書き換え、そのままエージェントへ貼り付けて使用してください。

> **もう一つのスペルブックとの使い分け**:
> - **本スペルブック (`docs/verification-spellbook.md`)**: リポジトリ固有のユーザー視点操作スキル（`verify-<app>`）と Feature Map を生成し、機能追加ごとの実機操作証跡取得や定期ドリフト保守を回すとき。
> - **[`skills/game-verification-loop/SPELLBOOK.md`](../skills/game-verification-loop/SPELLBOOK.md)**: 静的検査・テスト品質ラチェット・高速ゲート（`verify:fast` / `verify:deep`）・`fast-check` PBT・形式検証差分・録画 QA の「5層テスト基盤」を構築・運用するとき。

---

## 0. クイック選択ガイド（どの呪文を使うか）

| やりたいこと | 使う呪文 | 呼び出されるスキル |
| --- | --- | --- |
| リポジトリに初めて検証スキルと Feature Map を作る | 呪文 1-A / 1-B | `create-verification-skill` |
| 機能追加・バグ修正のついでに実機証跡まで出させる | 呪文 2-A | `verify-<app>` |
| PR 作成前に既存機能が壊れていないか一括証明する | 呪文 2-B | `verify-<app>` |
| 仕様変更で古くなった Feature Map を最新化する | 呪文 3-A | `maintain-verification-skill` |
| Feature Map 保守を毎日・毎週の自動実行に載せる | 呪文 3-B | `maintain-verification-skill` |
| 検証が落ちたときに「製品バグ vs テスト不備」を切り分ける | 呪文 4-A | `verify-<app>` + `maintain-verification-skill` |
| 既存の検証スキルへ新機能の Feature Map を追加する | 呪文 5-A | `verify-<app>` |

---

## 1. 初回導入：リポジトリへ検証スキルと Feature Map を作る

### 呪文 1-A：標準導入（任意のリポジトリ向け）

```text
`create-verification-skill` を使って、このリポジトリ専用のプロジェクト固有検証スキル（`.agents/skills/verify-【アプリ名】/`、Cursor 併用時は `.cursor/skills/verify-【アプリ名】/` 規約に合わせる）と Feature Map（主要 3〜5 機能）を作成してください。

要件:
- すべての起動・操作・撮影は必ずヘッドレス／オフスクリーンで行い、デスクトップにウィンドウを出さないこと
- 通常開発用ポートとは分離した隔離ポート・隔離データ領域を使い、停止時は自分が起動した PID のみ安全に終了すること
- 証跡（操作前後のスクリーンショット・ARIA/テキストスナップショット・永続化状態の読み戻し・`proof.json`）は `cleanup` 後も消えない別ディレクトリへ保存すること
- サンドボックス型シェル（Windows Job Object 等）でも途中終了しないよう、1 プロセス完結の `run` サブコマンドを用意すること
- 作成したスキル自身を実機で 1 機能以上通し実行し、`launch` -> `doctor` -> `drive` -> `cleanup` とクリーンアップ後の証跡残存を証明してから完了報告すること
- 既定ブランチへ直接コミットせず、専用ブランチで PR を作成すること（マージは行わない）
```

### 呪文 1-B：複数ランタイム（Web + ネイティブ / デスクトップ / モバイル等）があるリポジトリ向け

```text
`create-verification-skill` を使って、このリポジトリ専用の検証スキル（`verify-【アプリ名】`）と Feature Map を作成してください。

対象サーフェス:
- 主サーフェス（対話操作＋証跡撮影）: 【例: React/Vite Web アプリ（Playwright ヘッドレス）】
- 副次サーフェス（SKILL.md へ実行手順を明記）: 【例: UE5 `-RenderOffscreen` / Electron / Android Emulator ヘッドレス / CLI】

要件:
- 既存の検証・撮影スクリプトがある場合は車輪の再発明をせず優先活用すること
- 作成後、主サーフェスの主要機能 1 件以上を実機ヘッドレスで通し実行し、`cleanup` 後に証跡ファイルが残存することまで確認すること
- 変更は専用ブランチへコミットし、PR を作成して停止すること
```

---

## 2. 日常開発：実装・修正と同時に実機証跡を取らせる

### 呪文 2-A：機能実装・バグ修正 ＋ ユーザー視点の証跡提出（最重要）

```text
【実装・修正したい内容】を実装してください。

完了条件（この順番で証明してから報告すること）:
1. 静的検査・単体テストをすべて通す
2. このリポジトリの `verify-【アプリ名】` スキルに従い、変更した導線をヘッドレス実機で操作して検証する
3. 操作中・結果画面のスクリーンショット、ARIA スナップショット、リロード後の永続化確認（該当する場合）、および `pageErrors: 0` を示す `proof.json` を残す
4. `cleanup` 実行後、管理 PID が停止し証跡ファイルが残存していることを確認する
5. 報告には「変更要約」「確認すべき証跡画像・`proof.json` のパス」「PR URL」を必ず添えること
```

### 呪文 2-B：PR レビュー前の全機能スモーク証明

```text
現在の作業ブランチに対して `verify-【アプリ名】` の全マップ済み機能をヘッドレスで通し実行してください。

確認事項:
- `doctor` が正常終了すること
- 全機能で `pageErrors: 0`・全アサーション PASS であること
- `cleanup` 後にプロセス残留ゼロかつ証跡フォルダが残存していること
- 失敗した機能があれば修正前に「製品不具合 / Feature Map ドリフト / ハーネス不備」のいずれかを切り分けて報告すること
```

---

## 3. 鮮度維持：Feature Map と検証スキルの定期保守

### 呪文 3-A：手動ドリフト監査・修正 PR 作成

```text
`maintain-verification-skill` を実行して、このリポジトリの `verify-【アプリ名】` と `features/` を最新ソースと突合・実機検証してください。

制約:
- 編集範囲は検証スキル配下（`SKILL.md` / `features/` / 専用ハーネス）のみとし、製品コードは一切編集しないこと
- 製品側の実際の不具合を見つけた場合はドキュメントで隠蔽せず「製品不具合（Product Gap）」として別枠で報告すること
- 最終判定を `clean` / `changed` / `blocked` のいずれかで明示し、`changed` の場合のみ修正を 1 本の PR へまとめること（マージ不要）
```

### 呪文 3-B：定期自動保守の登録（スケジューラ / Cloud Agents 併用）

Antigravity の `/schedule` や Cursor Cloud Agents へ定期実行として登録する際の定型文です。

```text
毎週【例: 月曜 09:00】に【対象リポジトリパス】で `maintain-verification-skill` を実行し、全マップ済み機能の並列ソース照合とヘッドレス実機ライブ検証を行ってください。
- ドリフトがなければ `clean` として PR を作らず終了すること
- ドリフトやハーネス不備を実機確認できた場合のみ、検証スキル配下だけの修正 PR を 1 本作成すること
- 製品不具合またはブロック要因を検知した場合は、再現手順と証跡パスをまとめて通知すること
```

---

## 4. トラブルシュート：検証失敗時の切り分け

### 呪文 4-A：失敗時の 3 不変条件チェック＆原因切り分け

```text
`verify-【アプリ名】` の【機能ID】が失敗しました。以下を順に実行して原因を切り分けてください。

1. まず `doctor` を実行し、サーバー死活・対象コミット SHA・ポート所有権・実行環境を確認する
2. 失敗時の `failure.json`・コンソールエラー・最新スクリーンショットを読み取り、以下のどれに該当するか根拠付きで分類する:
   - A) 製品コードの回帰バグ（Product Gap）
   - B) UI 文言・導線変更による Feature Map 古び（Doc Drift）
   - C) セレクタ・タイムアウト等のハーネス不備（Harness Gap）
3. 切り分け後、必ず `cleanup` を実行して残存プロセスを回収する（証跡は消さない）
4. 修正に着手する前に、分類結果と推奨対応を短く報告する
```

---

## 5. 機能追加時の Feature Map 拡張

### 呪文 5-A：新機能のマップ追加＋ハーネス対応

```text
`verify-【アプリ名】` に【追加した機能名】のユーザー視点検証を追加してください。

手順:
- `features/README.md` の 4 見出し契約（`Sub-features` / `How to get to it (user POV)` / `Driving it with <harness>` / `Gotchas`）に従って機能ファイルを追加し、`features/README.md` の索引へ登録する
- 検証ハーネスへ該当 `--feature` を実装する（安定した ARIA ロール／アクセシブル名・`data-testid` 優先、状態変更がある場合はリロード／再読込による永続化確認を含む）
- 追加機能をヘッドレス実機で通し実行し、証跡残存とリポジトリ標準チェックを通過させたうえで作業ブランチから PR を作成すること
```

---

## 6. 別環境・別マシンへ `dstack` から導入する手順

- **Cursor**: Plugin / Skill Pack として `https://github.com/msandroid/dstack` を追加（`.cursor-plugin/plugin.json` の `skills: "./skills/"` から自動認識）。
- **Antigravity（Windows PowerShell）**:
  ```powershell
  git clone https://github.com/msandroid/dstack.git "$env:TEMP\dstack"
  Copy-Item -Recurse -Force "$env:TEMP\dstack\skills\create-verification-skill" "$env:USERPROFILE\.gemini\config\skills\"
  Copy-Item -Recurse -Force "$env:TEMP\dstack\skills\maintain-verification-skill" "$env:USERPROFILE\.gemini\config\skills\"
  ```
- **Antigravity（macOS / Linux）**:
  ```bash
  git clone https://github.com/msandroid/dstack.git /tmp/dstack
  cp -R /tmp/dstack/skills/create-verification-skill ~/.gemini/config/skills/
  cp -R /tmp/dstack/skills/maintain-verification-skill ~/.gemini/config/skills/
  ```

---

## 7. 運用時の 5 つの鉄則（チェックリスト）

1. **未実行のスキルを完了扱いにしない**: 新規作成・修正後は必ず `launch` -> `doctor` -> `drive` -> `cleanup` を実機で 1 回通す。
2. **証跡が `cleanup` を生き残ることを毎回確認する**: 一時プロセス情報（`scratch/` 等）と永続証跡（`test-results/` 等）を必ず別ディレクトリへ分離する。
3. **プロセス名での一括 kill を禁止する**: 終了させるのは自分が起動して記録した PID ツリーのみ。
4. **保守パスで製品コードを触らない**: `maintain-verification-skill` 実行中に見つかった製品バグはドキュメントで隠さず、別タスクとして報告する。
5. **必ずヘッドレス・非干渉で回す**: ブラウザは `headless: true`、ゲームエンジンはオフスクリーン描画を徹底し、作業中の画面・フォーカスを奪わない。
