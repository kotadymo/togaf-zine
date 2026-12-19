# 公式資料の到達状況と確認記録

確認日：2026-12-19 UTC
対象：TOGAF Enterprise Architecture Foundation / Practitioner、TOGAF Standard, 10th Edition

## 確認できた公式公開情報

- The Open Group のシラバス案内は、TOGAF Standard, 10th Edition の認定シラバス文書を X2202 と案内し、Foundation、Practitioner、Practitioner Bridge、Business Architecture Foundation の learning outcomes を対象としている。
- The Open Group Publications の X2202 製品ページは「The Open Group Certification for People: TOGAF Conformance Requirements (Multi-Level), Version 4.0」と表示し、公開日を 2022-10-17 と表示している。2026-12-19 時点で公式ページに掲載されていた版は Version 4.0。
- 同製品ページには無料PDF版の表示がある一方、ダウンロード操作は The Open Group のアカウントログインへ遷移する。本文はこの確認では取得できなかった。認証を回避していないため、本文・改訂履歴の直接照合は未実施。
- TOGAF Standard のオンライン本文候補（`https://pubs.opengroup.org/togaf-standard/`、`https://pubs.opengroup.org/togaf-standard/adm/`、`https://www.opengroup.org/togaf-standard-10th-edition`）を2026-12-19に直接取得しようとしたところ、いずれもHTTP 401だった。本文の別経路取得や認証回避は行っていない。
- 公式 OGEA-101 試験計画（ページ更新 2025-12-29）は、40問、60分、合格基準60%と、計画上の6区分（8/14/6/4/3/5問）を掲載している。
- 公式 OGEA-102 試験計画（ページ更新 2026-02-20）は、8つのシナリオ型設問、各4選択肢、5/3/1/0点、90分、合格基準60%を掲載している。

## 未確認として残す範囲

- X2202 Version 4.0 の公式PDF本文、131 Learning Outcome の正確な現行文言・全内訳・認知水準、ミラーとの逐語差分。
- 対象となる Knowledge Learning Plan（KLP）の正規本文と、X2202各項目が参照するKLP節の内容。
- 公式文書に含まれる詳細列挙項目を教材側の全内訳表と照合した結果。

したがって、`docs/syllabus-mapping.csv` と `docs/syllabus-subitems.csv` の項目は X2202 Version 4.0 公開ミラーに基づく制作割当として扱う。公式ページ上で書誌情報と試験計画を確認したことは、X2202本文やKLPの逐項検証を意味しない。本文を取得できていない項目は `verified` に変更しない。

## 参照先

- The Open Group, “Where Can I Find the Syllabus for TOGAF Certifications?” https://help.opengroup.org/hc/en-us/articles/32110062987154-Where-Can-I-Find-the-Syllabus-for-TOGAF-Certifications
- The Open Group Publications, X2202, https://publications.opengroup.org/x2202
- The Open Group, OGEA-101 exam plan, https://help.opengroup.org/hc/en-us/articles/32158230604050-What-Is-the-Exam-Plan-for-the-OGEA-101-TOGAF-Enterprise-Architecture-Part-1-Exam
- The Open Group, OGEA-102 exam plan, https://help.opengroup.org/hc/en-us/articles/32158246401042-What-Is-the-Exam-Plan-for-the-OGEA-102-TOGAF-Enterprise-Architecture-Part-2-Exam
- Existing publicly accessible X2202 mirror used by the project: https://www.avtechcn.com/pdf/togafrequirementsx2202.pdf
