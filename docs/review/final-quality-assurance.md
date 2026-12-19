# TOGAFシリーズ 第1稿 最終品質保証記録

> この記録は第1稿の履歴です。第2稿の修正・独立再評価の現行結果は[修正報告](second-draft-revision-report.md)、[品質評価](second-draft-quality-assessments.csv)、[シラバス監査](second-draft-syllabus-audit.md)、[設問監査](second-draft-question-audit.md)、[最終レビュー](second-draft-final-review.md)を参照してください。


更新：2026-12-20
状態：**ドラフト一式完了。公開判定は保留。**

## 成果物と確認結果

| 項目 | 結果 | 記録 |
|---|---|---|
| 全60話 | 001–060のHTML原稿を作成し、全話独立レビュー済み | `blog/posts/`、[執筆進捗](../writing-progress.md) |
| 設問 | 222問、答え・肢別理由・本文証跡を確認 | [設問台帳](../question-ledger.csv) |
| シラバス | 131 LOと88内訳を本文アンカーへ割当。全てdrafted、verified 0 | [対応表](../syllabus-mapping.csv)、[内訳](../syllabus-subitems.csv) |
| 用語集 | 120語、重複と必須列を検証 | [用語集](../glossary.csv) |
| ケースデータ | 17 CSV、101行。参照整合・計算・遷移を検証 | `data/` |
| ケースIDメタデータ | 本文で使うIDを24話に計133件追記。宣言漏れ検査を追加 | 記事先頭の`Data`、`scripts/validate_articles.py` |
| HTML構造・設問対応 | 60/60話、222/222問で合格 | `python scripts/validate_articles.py --require-all` |
| 計画・ケース整合 | 131 LO、88内訳、60話、222問、17 CSV/101行で合格 | `python scripts/validate_planning.py` |
| レスポンシブ表示 | ローカルChromium、320/600/1024pxで60/60合格。会話・図・表、解答開閉を確認 | `scripts/check_article_preview.py`、作業時の全話バッチ記録 |
| 問題の選択肢長 | 最長選択肢だけが正答となるのは47/222（21.2%） | 作業時の設問偏り監査。品質妥当性の代替指標ではない |
| 独立品質評価 | 平均89.37、中央値90、範囲85–92。95以上は0/60 | [全文校閲報告](full-proofreading-report.md)、[評価一覧](article-quality-assessments.csv) |

## 再実行したコマンド

```text
python scripts/validate_planning.py
PASS: 131 numbered LOs, 88 subitems, 60 episodes, 222 tracked questions; 17 case CSVs, 101 rows

python scripts/validate_articles.py --require-all
PASS: 60/60 articles; 222/222 drafted questions; 120 glossary terms; metadata, anchor links and HTML structure checked.

python scripts/audit_quiz_bias.py
ALL 222 questions: uniquely-longest correct 47 (21.2%)
```

プレビューの全60話バッチはCSS修正後に60/60合格。第058話の肢別理由だけを修正した後も、第058話のChromium 320/600/1024px確認を再実施して合格。実Bloggerテーマ・公開後の表示・投稿公開は実施していない。

## 公式資料と公開ゲート

The Open Groupの公式ページからX2202 Version 4.0の書誌情報と試験計画を確認した。X2202 PDF本文はアカウントログインが必要で、標準本文候補はHTTP 401のため、認証を回避せず取得を止めた。正規KLPとX2202本文の全項目・改訂履歴の逐項検証は未完了。出典・到達範囲は[公式資料の確認記録](official-source-verification.md)にまとめた。

公開ゲートは閉じたままとする。95点の品質目標を満たす話がなく、公式原典/KLPの逐項確認とBlogger実テーマの受入確認も未完了である。執筆・ローカル検証済みであることと、公式正確性・網羅性・公開準備完了とは区別する。
