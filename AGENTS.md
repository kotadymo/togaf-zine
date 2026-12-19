# AGENTS.md — 馬木まきの物語で学ぶTOGAF

## ミッション・範囲

このリポジトリでは、TOGAF Standard, 10th Editionに基づくEnterprise Architecture Foundation / Practitionerを、独自のSF世界と実務ケースから学ぶBlogger用全60話を制作する。ユーザーの最新指示を優先する。特に指定されない限り、mainを基準に担当範囲を変更し、既存の良い原稿・設定・記事番号・パーマリンク・設問IDを維持する。ユーザーの変更を巻き戻さない。Bloggerへの投稿、商用公開、画像生成・別リポジトリへの画像書込は別指示がある場合だけ。

## 着手時に読む正本

1. [PLAN.md](PLAN.md)：全60話、通常58話×3問＋058の40問＋059の8問＝222問。
2. [docs/editorial-rules.md](docs/editorial-rules.md)：文章、図表、HTML、出典・演習、品質基準。
3. [docs/article-outline.md](docs/article-outline.md)：担当話数と接続、学習目標、図解、演習案。
4. [docs/syllabus-mapping.md](docs/syllabus-mapping.md)、[docs/syllabus-mapping.csv](docs/syllabus-mapping.csv)、[docs/syllabus-subitems.csv](docs/syllabus-subitems.csv)：公式範囲の制作割当（原典確認は別途必要）。
5. [docs/story-bible.md](docs/story-bible.md)、[data/README.md](data/README.md)と関連CSV：時系列、権限、ケース値・承認状態の正本。
6. [docs/glossary.csv](docs/glossary.csv)、[docs/question-ledger.csv](docs/question-ledger.csv)、[docs/writing-progress.md](docs/writing-progress.md)。
7. [第001話](blog/posts/001-togaf-introduction.html)、[blog/templates/article-template.html](blog/templates/article-template.html)、[blog/css/blogger-dialogue.css](blog/css/blogger-dialogue.css)、[blog/README.md](blog/README.md)：試作・HTML仕様。
8. [第001話レビュー](docs/review/001-pilot-review.md)：品質確認の実例、未解決のゲート。

矛盾を見つけたら、勝手に用語・数値・話数を変えず根拠・影響と修正案を記録して整合させる。公式の解釈は原典を優先、物語の値はdataを優先、制作分担はPLAN/アウトラインを優先する。

## 公式情報のゲート

X2202 v4.0（2022-04）公開ミラーをもとに131 LO・88内訳の割当済み。公式最新版の原典・KLP本文の正規取得は未完了。公式案内・公式公開ページで確認した概説と、ミラー参照・教材独自の説明を明確に分ける。第001話は公開概説ベースの試作として作る。残りを制作する前に、正規アクセスでX2202最新版、改訂、KLPの該当箇所を確認する。アクセスできない場合は未確認箇所と作業範囲を記録し、許可なしに認証を回避したり資料を転載したりしない。原典未確認のLOをverifiedにしない。確認できる範囲のドラフトと管理資料の整備は可能だが、正式公開と「公式網羅完了」の宣言は禁止。

## 執筆の進め方

- 001〜057・060：本文3000〜6000字（目標4000〜5000字、計測定義は編集規約参照）。物語→まきとナビの吹き出し会話→専門解説→オリジナル図表・実務例→理解度チェック3問→振り返り→次回への接続。小さな成果や未解決事項を残す。058/059は模試形式の例外。
- まきは積極的で実直、早合点から考え直し、理由を述べて提案する。ナビは冷静な常体、まきを「まき」と呼ぶ。AIは問い返し・整理・比較・計算までで承認しない。投資・範囲・設計例外など、役割ごとの権限を設定どおり守る。
- 暫定案・承認版・将来の模擬実績を区別する。最初からすべて解決しない。ケースIDはコメントの管理情報、本文は読める名称と定義を使う。標準・Series Guide・架空の運用を区別。ADMの非線形性を維持し、個別の成果物を常に必須と断定しない。
- 用語は初出で日本語（English: 略称）を説明、以降は辞書の推奨表記。英語の名称は公式資料を確認し、辞書の確認待ちを隠さない。
- 各学習目標に対応した独自の4択。通常は基礎理解、適用・比較、ケース判断を段階化。全選択肢の根拠を付す。058は8/14/6/4/3/5で40問、059は8ケース各4案に5/3/1/0点（最大40点）。公式問題・試験機密の再現は禁止。
- 投稿タイトル・番号・ファイル名・パーマリンク・説明・ラベル・学習範囲・使用データ・制作状態・画像状態を冒頭コメントに記録。HTMLはBlogger本文フラグメント。JS、外部埋込、未登録画像リンクは禁止。CSSはテーマに1回登録。画像未制作は文字バッジを用いる。

## 分担・校閲・更新

- Codexで複数担当の利用が明示された場合は章単位で担当ファイルを分け、共有CSV・辞書は統合担当だけが編集。各担当は変更ファイル、自己検証、追加課題を報告する。並行単位の境界では冒頭・末尾の時系列を照合。
- 1話ごとにLOの証跡（記事#節ID・設問ID・成果物等）、設問台帳の状態・正答・根拠・全肢解説参照、進捗を更新。primary LOの本文が書けた段階はdrafted、verifiedは原典・実際の本文・設問を逐項照合して根拠を記録した場合のみ。補助的言及のみならplannedのままactual_evidenceを保持可。未執筆は空欄。設問状態drafted→reviewed→verified。差分原因を記録する。
- 校閲は内容、範囲、説明、物語、人物・会話、演習、公開品質。執筆者以外が可能な場合に独立確認。実施していない独立・原典・実機確認は未実施と書く。重大指摘が残る場合は点数が高くても公開しない。自己評価合計90以上を目標、独立確認は別管理。
- 公式の長文・図版、既存映画固有の物語・人物・台詞・デザイン・ロゴを再現しない。独自の世界・ケース・図解で解説。TOGAFはThe Open Groupの商標で、非公式教材。出典URL・文書名・版・章節・確認日を記録。

## 検証・コミット

`python scripts/validate_planning.py` で131 LO/88内訳/60話/222問、ケースFK、費用、依存を確認。`python scripts/validate_articles.py` で執筆済みHTML・問題・メタデータ・証跡・辞書を確認。全稿完了時は `python scripts/validate_articles.py --require-all`。各コマンドを実行し、結果はレビュー記録へ。追加依存やCIは原則不要。ブラウザが使える場合は320/600/デスクトップ幅で図表・吹き出し・リンク・コントラスト・スマホスクロールを検査。Blogger実画面の確認は明記して別途実施。

変更を最小限に整理し、状態矛盾・未コミットのユーザー作業・最新mainとの差を確認してから、ユーザー指示のブランチに通常コミットする。push後にコミットSHAとブランチ反映を確認。検査結果、残課題、更新ファイルを報告。強制push、秘密情報のコミット、削除・外部公開を無断実行しない。
