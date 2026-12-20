# 公式シラバス対応の管理 v2.0

対象は TOGAF Enterprise Architecture Foundation / Practitioner（TOGAF Standard, 10th Edition）。認定シラバスの公式文言を転載したものではなく、X2202第3章の番号に対応する独自日本語要約と教材制作割当。

## 基準・照合状況

- The Open Group [公式シラバス案内](https://help.opengroup.org/hc/en-us/articles/32110062987154-Where-Can-I-Find-the-Syllabus-for-TOGAF-Certifications) / [公式X2202配布先](https://www.opengroup.org/library/x2202)
- 公式シラバス案内は10th Edition認定文書としてX2202を示す。2026-12-19の公式配布ページではVersion 4.0（公開日2022-10-17）が表示されたが、PDF本文はダウンロード時にアカウントログインを要求されたため取得していない。項目内容・改訂履歴・KLP本文の正規原典照合は未完了。
- 制作割当に用いた本文：[X2202公開ミラー](https://www.avtechcn.com/pdf/togafrequirementsx2202.pdf) Version 4.0、第3章（元資料の記録では2022年4月）。131項目・内訳表はこのミラーに基づくドラフトであり、公式最新版との逐項差分は未確認。到達状況の証跡は[公式資料の確認記録](review/official-source-verification.md)を参照。
- 公式OGEA-101/102試験計画ページを2026-12-19に確認し、模試の形式・問数・配点を照合した。これはX2202本文やKLPの確認を代替しない。
- S0 Introduction and Core Concepts、S1 ADM、S2 ADM Techniques、S3 Applying the ADM、S4 Architecture Content、S5 EA Capability and Governance。G番号はX2202記載のガイド識別子。認定の学習項目を公式出題数と同一視しない。
- Bloom R=Remembering、U=Understanding、A=Applying。F7.3はミラーの水準表記に数字と名称の不一致があるためCHECK（原典確認待ち）、F8.1は水準記載なし（NA）。
- Part 1：[公式試験計画](https://help.opengroup.org/hc/en-us/articles/32158230604050-What-Is-the-Exam-Plan-for-the-OGEA-101-TOGAF-Enterprise-Architecture-Part-1-Exam)。Part 2：[公式試験計画](https://help.opengroup.org/hc/en-us/articles/32158246401042-What-Is-the-Exam-Plan-for-the-OGEA-102-TOGAF-Enterprise-Architecture-Part-2-Exam)。公開前に改訂・受験条件を再確認。

## 件数

| Unit | Foundation | Practitioner |
|---|---:|---:|
| 1 | 12 | 11 |
| 2 | 1 | 4 |
| 3 | 26 | 4 |
| 4 | 9 | 9 |
| 5 | 6 | 15 |
| 6 | 5 | 3 |
| 7 | 3 | 3 |
| 8 | 1 | 19 |
| 計 | 63 | 68 |

- [逐項対応表](syllabus-mapping.csv)：番号付き131 LO。primary_episode は主担当、supporting_episodes は補助。Level 2の学習にはLevel 1も含む。第3稿では主担当本文の説明アンカーと対応設問を点検し、必要なリンク先を整合した。親LOに内訳行がある場合は、その項目別の本文アンカーも含む。
- [内訳表](syllabus-subitems.csv)：指定21用語、16成果物、7リポジトリ分類などの列挙項目を別行で管理。88行すべてに項目IDまたは本文の具体的な説明・図表アンカーを割り当てた。親LOの網羅判定には子項目も必要。その他の項目の例示・詳細も正規原典へのアクセス後に照合する。
- [詳細アウトライン](article-outline.md)：各話の専門解説・図表・演習方針。[設問台帳](question-ledger.csv) には通常174問、模試48問の全222問があり、全問の正答・根拠・解説参照を記録する。第3稿の独立評価は[品質評価表](review/third-draft-quality-assessments.csv)、[設問監査](review/third-draft-question-audit.md)、[最終レビュー](review/third-draft-final-review.md)に記録する。
- status=planned：主担当原稿未執筆。drafted：主担当記事の本文証跡を記録済み、原典照合は未完了。verified：公式X2202/KLPの現行本文・該当記事・設問を逐項照合済みの場合のみ。現時点では131 LOと88内訳の本文証跡をdraftedとして記録し、公式原典本文・KLPの逐項確認はこの稿の対象外のためverifiedは0。本文アンカーの存在は公式範囲との一致を保証しない。設問222問は第3稿で独立レビューし、全件 `reviewed`。詳しくは[設問監査](review/third-draft-question-audit.md)と[最終レビュー](review/third-draft-final-review.md)を参照。
- 公式資格・公式教材ではない。試験機密や実際の試験問題の再現は行わない。
