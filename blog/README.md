# Blogger原稿の使い方

- 原稿：`posts/NNN-togaf-*.html`、シリーズ共通CSS：`css/blogger-dialogue.css`。Bloggerのテーマ「追加CSS」等へCSS本体を一度だけ設定（使用テーマによって画面名や場所が異なる）。
- 記事はHTML編集画面にフラグメントを貼り、冒頭コメントのTitle、Permalink、Description、Labelsを投稿欄に反映する。HTML内にh1・html/body・scriptは入れない。管理コメントは投稿前に削除可能（リポジトリ原稿には残す）。
- 試作001の画像は未制作。文字バッジを使用している。後から確認済みのTOGAF用画像へ置換する。ソース未確認のURLは公開しない。アイキャッチは画像工程で所定のBlogger separatorを最初のh2の前に追加。
- [共通テンプレート](templates/article-template.html) は複製用（投稿物ではない）。プレースホルダーはすべて解消。投稿前にプレビューで装飾、見出し、表、問題の開閉、リンクを確認する。Blogger実テーマでの検証は別途必要。
- 簡易ローカルプレビュー：リポジトリルートで `python scripts/preview_article.py 001 --output /tmp/togaf-preview.html`。生成したHTMLをブラウザで開く。公開せず確認専用。記事の内容とCSSを同一ファイルに結合するだけで、Bloggerテーマを再現したものではない。
- 任意の実ブラウザスモークテスト：PlaywrightとChromiumがインストールされた環境で `python scripts/check_article_preview.py 001`（ブラウザの実行ファイルを明示する場合は `--chromium /path/to/chromium`）。320/600/1024pxのはみ出し・表スクロール・解答開閉を確認する。スモークテスト後の目視・実Blogger確認も必要。追加依存は任意で、構造検証には不要。
