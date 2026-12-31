# Game Verification Loop (`game-verification-loop`)

ゲームプロジェクト向けの **5層エージェント検証・改善ループ**（Lean / Fast / Property Testing / Formal Verification / Headless Video QA）を提供する Antigravity / Cursor 両対応プラグイン＆スキルパックです。

参考原典: Ben Holmes「It's time to fix your agent's verification loop」

## 同梱構成

```text
game-verification-loop/
├── plugin.json                         # Antigravity プラグインマニフェスト
├── .cursor-plugin/plugin.json          # Cursor プラグインマニフェスト
├── SPELLBOOK.md                        # リポジトリ利用時の定型文・プロンプト集
├── assets/logo.svg                     # プラグインアイコン
├── rules/AGENTS.md                     # 常時適用される5層検証ループ規約
├── agents/game-verification-architect.md
└── skills/game-verification-loop/
    ├── SKILL.md                        # 導入・監査・運用プレイブック
    ├── SPELLBOOK.md                    # スキル同梱の定型プロンプト集（ルートと同内容）
    ├── scripts/
    │   ├── check_test_quality.py       # Layer 1: Lean テスト品質・実装結合監査ゲート
    │   ├── run_verify_loop.py          # Layer 2: 3層速度予算並列オーケストレーター
    │   ├── qa_loop.py                  # Layer 5: ヘッドレス録画QA -> Finding & 回帰雛形生成
    │   └── tests/test_verification_kit.py
    └── templates/
        ├── test_quality_policy.json
        ├── .oxlintrc.json
        ├── tdd-verification.md
        ├── verify_loop.config.json
        ├── property_invariants.template.test.ts
        ├── playwright.qa.config.template.ts
        └── ci.verification-loop.yml
```

## クイックスタート

- リポジトリでの具体的な呼び出し定型文は [`SPELLBOOK.md`](SPELLBOOK.md) を参照してください。

1. 任意のゲームリポジトリへ `templates/` の設定・ルール雛形をコピーし、プロジェクト固有のテストパスやコマンドに合わせて調整する。
2. 依存ツールを導入する:
   ```bash
   npm install --save-dev oxlint fast-check
   ```
3. 3層検証コマンドを `package.json` へ登録して実行する:
   - 毎ターン高速ゲート（目標 3〜10秒）: `python scripts/verify/run_verify_loop.py --tier fast`
   - PR前深層ゲート: `python scripts/verify/run_verify_loop.py --tier deep`
   - ヘッドレス録画QA・自動回帰テスト雛形生成: `python scripts/verify/qa_loop.py`

## 同梱スクリプト自己テスト

```bash
python -m unittest discover -s skills/game-verification-loop/scripts/tests -v
```
