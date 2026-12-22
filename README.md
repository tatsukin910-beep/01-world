# 01 WORLD

文字と 0・1・16進数 を行き来する、Python（Streamlit）製の小さなWebアプリです（v1.1）。

## 機能（6モード）
- 文字（日本語・英語・絵文字） → UTF-8の2進数
- UTF-8の2進数 → 文字（日本語・英語・絵文字）
- 文字（日本語・英語・絵文字） → UTF-8の16進数
- UTF-8の16進数 → 文字（日本語・英語・絵文字、`0x` プレフィックス対応）
- 16進数 → 2進数（1桁 = 4ビット、`0x` プレフィックス対応）
- 2進数 → 16進数
- 変換結果をテキストファイルで保存

## 自分のPCで実行

仮想環境を作成して依存パッケージをインストールします。

```bash
python -m venv .venv
```

Windows（PowerShell）の場合：

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

macOS / Linux の場合：

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

ブラウザーで表示されたアドレス（通常 `http://localhost:8501`）を開きます。

## 自動テストの実行

```bash
python -m unittest discover -s tests -v
```

## ファイル構成
- `app.py` — Streamlit UI 本体
- `converter.py` — 文字・2進数・16進数の変換ロジック
- `tests/test_converter.py` — 往復変換および異常系の自動テスト
- `requirements.txt` — 依存パッケージ定義
- `.gitignore` — Git 除外設定

## GitHubでコード公開・Web公開

1. GitHubで公開リポジトリ `01-world` を作成します。
2. このフォルダーのプロジェクトファイル（`app.py`, `converter.py`, `requirements.txt`, `README.md`, `.gitignore`, `tests/`）をコミット＆プッシュします（`.venv/` は `.gitignore` で除外されます）。
3. [Streamlit Community Cloud](https://share.streamlit.io/) にGitHubでサインインします。
4. **Create app** でリポジトリとブランチを選び、メインファイルに `app.py` を指定してデプロイします。
5. 発行されたアプリのURLを共有します。

GitHub PagesはPythonのStreamlitアプリを直接実行できません。Web公開にはStreamlit Community CloudなどのPython実行環境を使います。

## 注意
2進数・16進数から文字への復元は、UTF-8で正しく符号化されたバイト単位（2進数は8桁ずつ、16進数は2桁ずつ）の入力が必要です。Windowsのエラーコードは変換できますが、エラーの意味を解読するものではありません。
