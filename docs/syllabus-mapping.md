# 公式シラバス対応の管理 v1.0

対象は TOGAF Enterprise Architecture Foundation / Practitioner（TOGAF Standard, 10th Edition）。認定シラバスの公式文言を転載したものではなく、X2202第3章の番号に対応する独自日本語要約と教材制作割当。

## 基準・照合状況

- The Open Group [公式シラバス案内](https://help.opengroup.org/hc/en-us/articles/32110062987154-Where-Can-I-Find-the-Syllabus-for-TOGAF-Certifications) / [公式X2202配布先](https://www.opengroup.org/library/x2202)
- 確認に用いた本文：[X2202公開ミラー](https://www.avtechcn.com/pdf/togafrequirementsx2202.pdf) Version 4.0、2022年4月、第3章（2026-12-20照合）。公式配布先の直接取得・最新版との差分確認は未完了。制作前の原典確認ゲートは開いたまま。KLPの本文は別途正規アクセスで確認する。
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

- [逐項対応表](syllabus-mapping.csv)：番号付き131 LO。primary_episode は主担当、supporting_episodes は補助。Level 2の学習にはLevel 1も含む。
- [内訳表](syllabus-subitems.csv)：指定21用語、16成果物、7リポジトリ分類などの列挙項目を別行で管理。親LOの網羅判定には子項目も必要。その他の項目の例示・詳細も原典と照合して追記する。
- [詳細アウトライン](article-outline.md)：各話の専門解説・図表・演習方針、[設問台帳](question-ledger.csv) は予定IDとテーマ。第001話の3問は試作・根拠等を記録済み、残り219問は未制作。
- status=planned：学習枠への割当済み、主担当原稿未執筆（補助記事の証跡は記録可能）。drafted：主担当原稿の試作・証跡あり、原典確認・独立レビュー待ち。planned_evidence は予定節、actual_evidence は実際の原稿・節・設問の参照。現在はF1.2/F1.3/P1.1がdrafted、F1.4/F8.1は001補助、verifiedは0。執筆後、記事ファイルと節・設問/成果物IDを記入し、原典と逐項照合後にverifiedへ変更。原典未確認のままverifiedにしない。
- 公式資格・公式教材ではない。試験機密や実際の試験問題の再現は行わない。
