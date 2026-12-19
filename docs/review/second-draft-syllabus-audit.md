# 第2稿 シラバス対応監査

更新：2026-12-19。対象はFoundation/Practitionerの131件の番号付き学習目標と、88件の詳細内訳項目。

## 結果

| 対象 | 件数 | 第2稿の証跡状態 | 公式照合 |
|---|---:|---|---|
| Foundation learning outcomes | 63 | 本文アンカー・関連設問IDを記録 | drafted 63、verified 0 |
| Practitioner learning outcomes | 68 | 本文アンカー・関連設問IDを記録 | drafted 68、verified 0 |
| 詳細内訳項目 | 88 | 項目IDまたは具体的な説明・図表アンカーを記録 | drafted 88、verified 0 |
| 合計 | 131 LO + 88内訳 | すべて証跡リンクを記録 | verified 0 |

`docs/syllabus-mapping.csv` は各LOに主担当記事内の具体的なLOアンカーまたは説明小見出しを記録し、該当する設問IDを対応付けた。親LOに詳細内訳がある場合は、項目ごとの記事アンカーも追加した。`docs/syllabus-subitems.csv` の88行は、項目ID、小見出し、図表、または本文の直接説明を指す。これらの証跡欄に汎用の `#explanation` リンクは残っていない。

## 検証

- `python scripts/validate_planning.py`：131 LO、88内訳、60話、222問、ケースCSV17件・101行と参照整合を確認。
- `python scripts/validate_articles.py --require-all`：全記事アンカーと設問参照の存在を確認。学習目標IDにピリオドを含むリンクも検査できるよう、検証スクリプトを更新した。
- 独立校閲者は担当範囲ごとにLOタグ、根拠アンカー、設問との対応を確認した。評価表と最終所見は[品質評価表](second-draft-quality-assessments.csv)および[最終レビュー](second-draft-final-review.md)に記録した。

## 公式資料の制約

The Open Groupのシラバス案内はX2202を認定文書として示し、公式配布ページにはVersion 4.0（2022-10-17）が掲載されていた。無料PDFの取得操作はアカウントログインへ遷移し、TOGAF Standard本文の候補URLはHTTP 401を返したため、認証回避をせず本文取得を中止した。KLP正規本文も取得できていない。

したがって本表は公開ミラーに基づく制作・記事証跡の対応表であり、現行X2202/KLPの正規文言、改訂履歴、全内訳との逐項照合ではない。全131 LO・88内訳の状態を `drafted` に保ち、`verified` にしていない。正式な網羅性確認は、正規本文にアクセスできた後に再実施する。
