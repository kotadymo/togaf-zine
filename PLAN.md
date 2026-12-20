# TOGAFで挑むスター・ウォーズ — 全60話 詳細制作計画 v1.0

〜馬木まき、銀河全体の設計図を作ります！〜

- 策定日：2026-12-19
- シリーズ：馬木まきの物語で学ぶラボ 第7弾（M07）
- 対象：`kotadymo/togaf-zine` / `main`
- 全体制作ロードマップ：[CISSPリポジトリ ROADMAP.md](https://github.com/kotadymo/cissp-zine/blob/main/ROADMAP.md)
- 状態：第3稿の全60話・222問の改稿、独立評価、最終QAを完了。対応再採点平均は第2稿85.87点→第3稿87.03点（評価者は話数範囲ごとに異なり、001は既存点を継承）、95点以上0/60。指定検証はPASS。公式X2202/KLP本文との逐項照合は今回の対象外で、全131 LOと88内訳はdrafted・verified 0を維持。Blogger実テーマ未確認のため公開ゲートは閉鎖。投稿、画像制作、固定ページ作成は対象外。

## 1. 企画・到達目標

銀河規模の組織・技術・地域間連携という世界観に着想を得た独自の架空組織を舞台に、馬木まきがエンタープライズアーキテクトとして、事業目的と組織・情報・アプリケーション・技術をつなぐ設計を学ぶ。TOGAFを単なる用語集、開発工程、IT製品カタログとして扱わず、変革を導くための意思決定と継続的なアーキテクチャ活動として説明する。

対象読者はIT基礎知識を持つ初学者、業務改善・IT企画・設計・運用の実務者、TOGAF Enterprise Architecture Foundation / Practitioner受験準備者。ITIL、PMBOK、BABOK、DMBOK、CISSP、QC検定の既習知識とも接続するが、本シリーズ単独でも理解できる。

到達目標：

1. EAの目的、価値、四つのアーキテクチャ領域、TOGAFの構成を説明できる。
2. ADMの各フェーズの目的、前提、主要成果、要求管理と反復の関係を整理できる。
3. 現状と目標の差、関係者の利害、リスク・制約・価値を根拠に選択肢を比較できる。
4. 一つのケースから業務・データ・アプリケーション・技術の設計を関連付け、ギャップ、ロードマップ、移行計画、適合確認へつなげる。
5. Foundationの知識理解とPractitionerのケース判断を区別して演習できる。資格取得や合格を保証しない。

## 2. 公式範囲・版管理

### 2.1 基準と参照資料

基準は **TOGAF Standard, 10th Edition** と、それに基づく TOGAF Enterprise Architecture Foundation / Practitioner。TOGAF 9.2の旧認定と混同しない。Business Architecture Foundation、Practitioner Bridge、Applied Practitioner等は別の認定・資格経路として扱い、今回の主対象に含めない。業務アーキテクチャ技法はEAの学習に必要な範囲で扱う。

2026-12-19時点で参照した資料：

- [TOGAF Standardの構成（The Open Group）](https://help.opengroup.org/hc/en-us/articles/32726995273362-Understanding-the-TOGAF-Standard)
- [Foundation資格概要](https://help.opengroup.org/hc/en-us/articles/32127409055378-TOGAF-Enterprise-Architecture-Foundation-Certification-Overview)
- [Practitioner資格概要](https://help.opengroup.org/hc/en-us/articles/32127464135698-TOGAF-Enterprise-Architecture-Practitioner-Certification-Overview)
- [公式シラバス案内](https://help.opengroup.org/hc/en-us/articles/32110062987154-Where-Can-I-Find-the-Syllabus-for-TOGAF-Certifications)
- [公式X2202配布案内](https://www.opengroup.org/library/x2202) — The Open Group Certification for People: TOGAF Certification Program Conformance Requirements (Multi-Level)。本計画では公式案内で文書番号を確認し、2022年4月発行版の公開ミラー [X2202 PDF](https://avtechcn.com/pdf/togafrequirementsx2202.pdf) の第3章の単元構成と主要Learning Outcomeを参照した。公式配布先の本文直接取得は未完了。制作前に公式最新版の版・更新記録・逐項内容を確認し差分を管理する。
- [Part 1試験計画 OGEA-101](https://help.opengroup.org/hc/en-us/articles/32158230604050-What-Is-the-Exam-Plan-for-the-OGEA-101-TOGAF-Enterprise-Architecture-Part-1-Exam)
- [Part 2試験計画 OGEA-102](https://help.opengroup.org/hc/en-us/articles/32158246401042-What-Is-the-Exam-Plan-for-the-OGEA-102-TOGAF-Enterprise-Architecture-Part-2-Exam)
- [Part 2の参照資料](https://help.opengroup.org/hc/en-us/articles/32109993154066-What-Open-Book-Is-Provided-With-the-TOGAF-Enterprise-Architecture-Part-2-Exam)
- [公式学習教材案内](https://help.opengroup.org/hc/en-us/articles/14728008055057-Where-Can-I-Find-Study-Materials-for-the-TOGAF-Standard-10th-Edition)

Fundamental Contentの6文書（Introduction and Core Concepts、ADM、ADM Techniques、Applying the ADM、Architecture Content、Enterprise Architecture Capability and Governance）を中心とし、適用ガイド（実務者向けADM、EA能力の確立、Business Models、Capabilities、Value Streams、Business Scenarios、Information Mapping、Organization Mapping、Risk and Security、Enterprise Agility、Digital Enterprise等）を必要に応じて参照する。適用ガイドと標準本文の区別、公式要求と独自の発展例の区別を徹底する。

### 2.2 試験対策の設計

| 項目 | Foundation Part 1 | Practitioner Part 2 |
|---|---|---|
| 試験コード | OGEA-101 | OGEA-102 |
| 評価の主眼 | 知識・理解 | 文脈に応じた適用・分析 |
| 設問 | 40問・単一選択 | 8問・ケース型、最善の1案を選択 |
| 時間 | 60分 | 90分 |
| 合格基準 | 24/40（60%） | 24/40点（60%） |
| 採点 | 正答1点、誤答0点 | 選択肢に5・3・1・0点 |
| 参照資料 | 閉鎖式 | 公式試験画面内の指定資料（任意の資料の持込を意味しない） |
| 対応模試 | 第058話 | 第059話 |

試験の受験方法、言語・時間の追加措置、受験前提条件、受験料、Combined試験・Bridgeの詳細および改訂は公開時点で公式情報を再確認。通常記事の設問とは本試験の公式問題を混同しない。問題はすべて独自作成する。

第058話は公式Part 1試験計画の配分と同じ形式の独自40問：基礎概念8、ADM概要14、技法6、ADM適用4、ガバナンス3、アーキテクチャ内容5（計40）。定義・資格制度は対応する論点の説明や関連演習に組み込み、独立した出題比率を捏造しない。

第059話は8ケース、各4択・配点5/3/1/0を一度ずつ使用。1〜8のLevel 2単元を主担当各1ケースに割り当てる制作上の配分であり、公式試験の固定出題配分ではない。各選択肢の適否の程度をケース条件から説明し、単なる用語暗記・不自然な捨て選択肢にしない。ケース間の複合論点も扱う。

### 2.3 X2202第3章 Learning Unit単位の計画対応

FはLevel 1、PはLevel 2。以下は単元単位の初期対応で、公式逐項対応・本文網羅性・合格保証ではない。章内の詳細表のF/Pは略記。

| ID | 主題（日本語要約） | 主に扱う話 |
|---|---|---|
| F1 | EA基本概念 | 001〜008、011、020、029、038 |
| F2 | 用語定義 | 002〜008、025、031〜041、044〜045 |
| F3 | ADMの目的と成果・全体の流れ | 009〜015、019〜023、036、041〜054 |
| F4 | ADM支援技法 | 012、014、018、020、029、033、035、038〜040、043 |
| F5 | ADM適用・反復、分割、粒度 | 005〜006、010、014、054 |
| F6 | ガバナンス | 011、013、049〜051 |
| F7 | アーキテクチャ内容と成果物 | 008、012、015〜017、019〜023、030、032、035〜036、040〜041、047〜053、055 |
| F8 | 資格制度 | 001、057、058、060 |
| P1 | EAの文脈・能力・ガバナンス | 001〜004、006、009、011〜014、024、049、051、054〜055 |
| P2 | 関係者・関心事・トレードオフ | 016〜018、022、030、040 |
| P3 | Phase A・ビジョン | 015〜021、039 |
| P4 | Phase B/C/D・設計開発 | 023〜041 |
| P5 | Phase E/F/G・実現／移行／統制 | 042〜051 |
| P6 | Phase H・変更管理 | 052〜053 |
| P7 | 要求管理 | 022、041、053 |
| P8 | ADM支援手段と技法 | 005〜008、010、014、018、020、025〜029、032、035、038〜039、043、051、054〜055 |

**作成着手ゲート**：X2202公式最新版の第3章§3.1と§3.2を取得し、各番号付きLearning Outcome、サブ項目（用語、成果物、技法、列挙要素）、認知水準、KLP参照箇所、版・照合日を `docs/syllabus-mapping.csv` に記録する。各行に担当記事・本文の節・設問IDまたは評価方法、状態（未着手/執筆済/検証済/対象外）、根拠を付す。対象外は理由を記す。未対応があれば60話の配分を改訂してから執筆する。公開前に最新制度を再確認。

## 3. 物語・キャラクター・共通ケース

- 舞台：独自の架空世界「アステラ星域連携局」。複数の独立した星系を結び、医療物資・救援輸送・情報共有を担う公共連携組織。各星系の自律性を尊重しながら、配送遅延、データ不一致、アプリ重複、通信基盤の老朽化を解消するため、段階的な変革を進める。
- 馬木まき：新任のエンタープライズアーキテクト。最初は優れた技術を採用すれば改善できると考えるが、事業目的、関係者、現状調査、価値、合意、ガバナンスの重要性を学ぶ。既存シリーズの赤橙色短髪・編み込み・白い前髪を基本に、白／紺の近未来アーキテクト制服、青いアクセントの独自デザインを暫定案とする。
- 支援ナビゲーター：AIの相棒。青白いホログラムの独自デジタルアバターを暫定案とし、図解・論点整理・比較を支援する。承認権限や事実確定の権限を持たず、人が責任を負う。外観は制作前にキャラクターシートで確定する。
- 連携評議会／スポンサー：変革目的と資源配分を決定。Architecture Boardは委任範囲で設計の整合・例外を審査。医療・輸送・財務部門、地域代表、データ責任者、実装チーム、運用担当、セキュリティ・法務担当を別役割として設定する。
- 物語の軸は対立を武力で解決することではなく、関係者の合意、調査、設計、段階的移行と改善。既存作品の固有キャラクター・地名・組織・具体的な造形・台詞・出来事を再現しない。

共通ケースの初期問題は、①区域ごとに異なる配送ID、②配送依頼と在庫情報の分断、③共通認証・連携仕様の不足、④遠隔地域の接続不安定、⑤責任と変更承認の曖昧さ。先行調査→ビジョン→B/C/D→E/F→G→Hを物語上の大きな流れとするが、ADMを一本道と説明しない。第022話の要求台帳を以後の全フェーズで維持し、変更を受けた再反復を別エピソードで示す。

物語と演習の共通データはすべて架空。数字を本物の組織の実績として示さない。初期値・目標・実測・推測を分け、後話で都合よく変更しない。成果物は draft / approved / superseded を区別し、承認者・版・参照関係を持たせる。

## 4. 全60話の構成

60話は学習・制作上の配分であり、出題比率そのものではない。

| 部 | テーマ | 話数範囲 | 話数 |
|---|---|---|---:|
| 1 | EAの基礎と銀河の課題 | 001〜008 | 8 |
| 2 | ADM・準備フェーズ | 009〜015 | 7 |
| 3 | フェーズAと要求・ステークホルダー | 016〜022 | 7 |
| 4 | フェーズB ビジネスアーキテクチャ | 023〜030 | 8 |
| 5 | フェーズC データ・アプリケーションアーキテクチャ | 031〜036 | 6 |
| 6 | フェーズD テクノロジーアーキテクチャ | 037〜041 | 5 |
| 7 | フェーズE・F 実現と移行計画 | 042〜048 | 7 |
| 8 | フェーズG・Hと継続改善 | 049〜054 | 6 |
| 9 | 横断技法・統合ケース | 055〜057 | 3 |
| 10 | 模擬試験とエピローグ | 058〜060 | 3 |
| | 合計 | 001〜060 | 60 |

各話のBlogger投稿タイトルは `【TOGAF】学習タイトル｜物語風サブタイトル【NNN】` に統一する。表の主題・物語の転換点・成果物は執筆の基準とし、詳細3学習目標、会話の転換点、図解案、3問の設問方針、画像プロンプトは `docs/article-outline.md` に展開する。

### 第1部 EAの基礎と銀河の課題（8話）

| No. | 学習タイトル | 物語風サブタイトル | 学習主題 | 物語の転換点 | 演習・成果物 | 対応単元 | ファイル名 |
|---|---|---|---|---|---|---|---|
| 001 | TOGAFとは？ | 馬木まき、銀河全体の設計図を作ります！ | EAの目的、価値、TOGAFと資格の位置づけ | 複数星系のサービスが分断される | 目的・便益・関係者の整理 | F1,F8,P1 | 001-togaf-introduction.html |
| 002 | 企業・エンタープライズの境界 | 銀河のどこまでが私たちの組織ですか？ | enterprise、境界、抽象化、エンタープライズの構造 | 独立した星系と共同機関の権限が曖昧 | 対象範囲図 | F1,F2,P1 | 002-togaf-enterprise-scope.html |
| 003 | アーキテクチャの4領域 | 宇宙船の設計図だけでは足りません！ | BDAT、領域間依存、アーキテクチャの目的 | 輸送遅延の原因を技術だけに求める | 4領域の対応表 | F1,F2,P1 | 003-togaf-four-domains.html |
| 004 | 現状・目標・移行アーキテクチャ | 理想の銀河を一夜で作れますか？ | Baseline、Target、Transition、Candidate、ギャップ | 現状の記録と将来構想が混同 | 状態の区別とギャップ表 | F1,F2,P1 | 004-togaf-architecture-states.html |
| 005 | TOGAF標準の構造と活用 | 分厚い設計書はすべて読むべきですか？ | Fundamental Content、Series Guides、BoK、Library、適用 | 一律テンプレートを押し付ける案 | 参照ガイド選択表 | F1,F5,P8 | 005-togaf-standard-structure.html |
| 006 | アーキテクチャの粒度と分類 | 銀河地図と基地の間取りは違います！ | Strategic、Segment、Capability、Landscape、抽象化、計画目的 | 広域計画と基地計画の粒度が不一致 | 地図の粒度と計画範囲表 | F1,F2,F5,P1,P8 | 006-togaf-architecture-levels.html |
| 007 | Enterprise ContinuumとRepository | 以前の設計を再利用できませんか？ | Continuum、Repository、Landscape、参照・標準・統治・要求・解決策などの事例用資産用途グループ | 資料が散在し再利用不可 | 設計資産の分類と保存先 | F1,F2,P8 | 007-togaf-continuum-repository.html |
| 008 | 成果物・アーティファクト・構成要素 | 設計図と部品と提出資料は同じですか？ | Deliverable、Artifact、Building Block、ABB/SBB、Metamodel、ACF | 成果物の意味がチームごとに異なる | 用語対照表と関係図 | F1,F2,F7,P8 | 008-togaf-architecture-content.html |

### 第2部 ADM・準備フェーズ（7話）

| No. | 学習タイトル | 物語風サブタイトル | 学習主題 | 物語の転換点 | 演習・成果物 | 対応単元 | ファイル名 |
|---|---|---|---|---|---|---|---|
| 009 | ADMの全体像 | 銀河再建の地図をどう描きますか？ | Preliminary、A〜H、Requirements Management、情報流 | フェーズを順番固定の作業と誤解 | ADMと成果物の独自関係図 | F3,P1 | 009-togaf-adm-overview.html |
| 010 | ADMの反復・並行・テーラリング | やり直しは計画の失敗ですか？ | iteration、partitioning、scoping、同時進行、draft/approved | 新情報でフェーズを再検討 | 短い反復計画 | F3,F5,P8 | 010-togaf-adm-iteration.html |
| 011 | EA能力の確立 | 設計する組織にも設計が必要です！ | Preliminary、Architecture Capability、役割、成熟度、リーダーシップ | EAの責任者がいない | 能力・役割の改善計画 | F1,F3,F6,P1 | 011-togaf-architecture-capability.html |
| 012 | アーキテクチャ原則 | 全星系で守るルールを決めよう！ | Name、Statement、Rationale、Implications、原則の品質 | 地域独自仕様の対立 | 原則カード | F4,F7,P1 | 012-togaf-architecture-principles.html |
| 013 | アーキテクチャガバナンスと委員会 | 設計案は誰が承認しますか？ | Architecture Board、Governance、意思決定権限 | 設計と投資の承認が混同 | 委員会の憲章と責任表 | F6,P1 | 013-togaf-governance-board.html |
| 014 | スコープ・分割と相互運用性 | 広大な銀河を一度に設計できません！ | partitioning、interoperability、外部制約、再利用 | 星系ごとの分割案と共通基盤の衝突 | 分割境界とインターフェース | F3,F4,F5,P1,P8 | 014-togaf-scope-partition.html |
| 015 | アーキテクチャ作業の依頼 | 正式な任務を引き受けます！ | Request for Architecture Work、初期能力評価、スポンサー、目的 | 評議会が変革を依頼 | 作業依頼書・準備成果の確認 | F3,F7,P3 | 015-togaf-architecture-work-request.html |

### 第3部 フェーズAと要求・ステークホルダー（7話）

| No. | 学習タイトル | 物語風サブタイトル | 学習主題 | 物語の転換点 | 演習・成果物 | 対応単元 | ファイル名 |
|---|---|---|---|---|---|---|---|
| 016 | ステークホルダーと関心事 | 全員の願いが一致しません！ | stakeholder、concern、責任、関与度 | 輸送・医療・財務の要求が対立 | ステークホルダーマップ | F7,P2 | 016-togaf-stakeholders.html |
| 017 | ビューとビューポイント | 同じ銀河を違う視点から見よう！ | view、viewpoint、concern、伝達 | 評議会と技術者で必要な図が違う | 関心事とビューの対応 | F7,P2 | 017-togaf-views-viewpoints.html |
| 018 | ビジネスシナリオ | 困りごとから設計を始めます！ | business scenario、目標・環境・関係者・課題 | 救援物資の配送が遅れる | 現状と望ましい結果のシナリオ | F4,P2,P8 | 018-togaf-business-scenarios.html |
| 019 | Architecture Visionと作業範囲 | どんな銀河を目指しますか？ | Phase A、drivers、goals、constraints、vision、価値 | 目的と技術導入が入れ替わる | ビジョンと成功基準 | F3,F7,P3 | 019-togaf-vision-scope.html |
| 020 | 能力・変革準備度とリスク | 新システムを受け入れる準備はありますか？ | Capability Assessment、Business Transformation Readiness、risk/security | 遠隔拠点の教育と接続不安 | 準備度・リスク台帳 | F1,F4,F7,P3,P8 | 020-togaf-readiness-risk.html |
| 021 | 作業範囲合意とコミュニケーション | 設計の約束を文書にします！ | Statement of Architecture Work、Communications Plan、承認 | スポンサーが範囲・指標を確認 | 作業合意書・伝達計画 | F3,F7,P3 | 021-togaf-statement-work.html |
| 022 | 要求管理とトレードオフ | 途中で要求が変わっても大丈夫？ | 全フェーズの要求管理、Requirements Specification、Impact Assessment、優先順位 | 医療とコストの要求衝突 | 要求台帳と変更影響表 | F3,F7,P2,P7 | 022-togaf-requirements-management.html |

### 第4部 フェーズB ビジネスアーキテクチャ（8話）

| No. | 学習タイトル | 物語風サブタイトル | 学習主題 | 物語の転換点 | 演習・成果物 | 対応単元 | ファイル名 |
|---|---|---|---|---|---|---|---|
| 023 | ビジネスアーキテクチャの進め方 | 技術を選ぶ前に仕事を理解します！ | Phase B、Business Principles/Goals/Drivers、現状・目標、共通開発手順 | 救援輸送の流れを調査 | 業務設計の入力・成果表 | F2,F3,F7,P4 | 023-togaf-business-architecture.html |
| 024 | ビジネスモデルと価値 | 銀河連携局は何の価値を生みますか？ | business model、提供価値・受益者・資源 | 拠点の運営目的がばらばら | 価値提供モデル | F2,P1,P4 | 024-togaf-business-model.html |
| 025 | ビジネスケイパビリティ | どんな能力が必要なのですか？ | capability、capability mapping、現状能力 | 配送調整能力が不足 | 能力マップと評価 | F2,P4,P8 | 025-togaf-capability-map.html |
| 026 | バリューストリーム | 荷物が届くまでの価値を追いかけよう！ | value stream、段階、関係者、能力対応 | 部門最適化による待ち時間 | 価値の流れと能力の対応図 | P4,P8 | 026-togaf-value-stream.html |
| 027 | 組織マップ・責任 | この業務の責任者は誰ですか？ | organization mapping、役割、関係、能力 | 拠点間の承認が重複 | 組織・責任対応表 | F2,P4,P8 | 027-togaf-organization-map.html |
| 028 | 情報マッピング | 配送先の情報は誰が持っていますか？ | information mapping、業務情報概念、能力との接続 | 同義語が異なる意味で使用 | 業務情報マップ | P4,P8 | 028-togaf-information-map.html |
| 029 | 現状・目標業務とギャップ分析 | 足りないものを見つけます！ | gap analysis、候補構成要素、影響、比較 | 新旧手順を比べる | 業務ギャップ表 | F1,F4,F7,P4,P8 | 029-togaf-business-gap.html |
| 030 | ビジネスアーキテクチャの確認 | この設計で救援は早くなりますか？ | 利害調整、レビュー、Architecture Definition Document | 要件と設計の整合を審査 | 業務設計と要求トレース | F7,P2,P4 | 030-togaf-business-review.html |

### 第5部 フェーズC データ・アプリケーションアーキテクチャ（6話）

| No. | 学習タイトル | 物語風サブタイトル | 学習主題 | 物語の転換点 | 演習・成果物 | 対応単元 | ファイル名 |
|---|---|---|---|---|---|---|---|
| 031 | データアーキテクチャの進め方 | 星系ごとにデータが違っています！ | Phase C Data、データ資産、現状・目標 | 配送IDの重複が発覚 | データ資産・関係の一覧 | F2,F3,P4 | 031-togaf-data-architecture.html |
| 032 | データモデルとライフサイクル | 同じ貨物を違う名前で呼ばないで！ | 概念・論理モデル、データ所有者、ライフサイクル | データ管理責任が不明 | データモデルと管理責任 | F2,F7,P4,P8 | 032-togaf-data-model.html |
| 033 | データ共有・品質・セキュリティ | 共有していい情報と悪い情報がある！ | データ保護、相互運用性、品質、リスク、安全性設計 | 機密の配送先情報が混在 | 共有条件と品質要件 | F4,P4 | 033-togaf-data-governance.html |
| 034 | アプリケーションアーキテクチャ | 同じ仕事のアプリが三つあります！ | Phase C Application、ポートフォリオ、業務との対応 | 重複機能が予算を圧迫 | アプリケーション・能力マトリクス | F2,F3,P4 | 034-togaf-application-architecture.html |
| 035 | アプリケーション連携と構成要素 | システム同士は会話できますか？ | インターフェース、ABB/SBB、統合、依存関係 | 配送結果が共有されない | 連携図と技術非依存要件 | F4,F7,P4,P8 | 035-togaf-application-integration.html |
| 036 | 情報システム設計の統合 | データとアプリの設計図を重ねよう！ | 現状・目標、ギャップ、要求、候補ロードマップ、Phase C成果 | データ所有者とアプリ責任の不整合 | C成果物と統合レビュー | F3,F7,P4 | 036-togaf-information-systems-review.html |

### 第6部 フェーズD テクノロジーアーキテクチャ（5話）

| No. | 学習タイトル | 物語風サブタイトル | 学習主題 | 物語の転換点 | 演習・成果物 | 対応単元 | ファイル名 |
|---|---|---|---|---|---|---|---|
| 037 | テクノロジーアーキテクチャ | 宇宙の通信基盤を設計します！ | Phase D、現状・目標技術、プラットフォーム、制約 | 拠点の通信品質に差 | 技術サービス・構成表 | F2,F3,P4 | 037-togaf-technology-architecture.html |
| 038 | 技術標準と参照アーキテクチャ | 通信装置を全部同じ製品にすべき？ | standards、参照モデル、Continuum、再利用 | 技術標準と製品指定を混同 | 標準カタログと選択根拠 | F1,F4,P4,P8 | 038-togaf-technology-standards.html |
| 039 | セキュリティとレジリエンスの統合 | 安全に止まらないシステムを作れますか？ | リスク・セキュリティ横断、可用性、復旧、要求 | 医療拠点の通信が停止 | リスク・要求と設計の対応 | F4,P3,P4,P8 | 039-togaf-architecture-security.html |
| 040 | 技術ギャップと選択肢比較 | 古い基地をどうつなげますか？ | gap、trade-off、制約、候補ABB/SBB、依存 | 全面更改か段階移行かで対立 | 技術ギャップと比較表 | F4,F7,P2,P4 | 040-togaf-technology-gap.html |
| 041 | 4領域の設計を統合 | 銀河全体の設計図がつながりました！ | B/C/D成果、ADD、ARS、候補Roadmap、横断トレース | 領域間の不整合を発見 | 4領域の整合レビュー | F3,F7,P4,P7 | 041-togaf-architecture-definition.html |

### 第7部 フェーズE・F 実現と移行計画（7話）

| No. | 学習タイトル | 物語風サブタイトル | 学習主題 | 物語の転換点 | 演習・成果物 | 対応単元 | ファイル名 |
|---|---|---|---|---|---|---|---|
| 042 | 機会と解決策 | 何から実現すればよいですか？ | Phase E、実装・移行戦略、機会・実現可能性 | 全拠点同時の案が成立しない | 解決策候補と評価 | F3,P5 | 042-togaf-opportunities-solutions.html |
| 043 | ギャップ・解決策・依存関係の統合 | 四つの設計図の不足を一つにまとめます！ | Implementation Factor Catalog、Consolidated Gaps/Solutions/Dependencies、Definition Increments | 重複する改修項目 | 統合ギャップと依存行列 | F4,P5,P8 | 043-togaf-consolidated-gaps.html |
| 044 | ワークパッケージ | 仕事をどの単位に分けますか？ | work package、実装アプローチ、依存関係、成果 | 共通ID基盤と配送アプリの先後 | ワークパッケージ表 | F2,F3,P5 | 044-togaf-work-packages.html |
| 045 | 移行アーキテクチャ | 古い銀河と新しい銀河が共存します！ | Transition Architecture、段階的移行、共存、実装戦略 | 一部星系のみ先行導入 | 移行状態図 | F2,F3,P5 | 045-togaf-transition-architectures.html |
| 046 | 移行の優先順位と事業価値 | 限られた予算を何に使いますか？ | Phase F、business value、コスト、リスク、依存と優先順位 | 予算と救援優先度が衝突 | 透明な優先順位表 | F3,P5 | 046-togaf-migration-priority.html |
| 047 | アーキテクチャロードマップ | いつ何が実現するか整理しよう！ | Architecture Roadmap、移行状態、依存、確認 | 進捗日付と成果の混同 | 実現ロードマップ | F3,F7,P5 | 047-togaf-architecture-roadmap.html |
| 048 | 実装・移行計画と合意 | 設計から実装へバトンを渡します！ | Implementation and Migration Plan、調整、費用・便益、ガバナンスモデル | 地域展開の日程調整 | 計画・承認・引継ぎチェック | F3,F7,P5 | 048-togaf-implementation-migration-plan.html |

### 第8部 フェーズG・Hと継続改善（6話）

| No. | 学習タイトル | 物語風サブタイトル | 学習主題 | 物語の転換点 | 演習・成果物 | 対応単元 | ファイル名 |
|---|---|---|---|---|---|---|---|
| 049 | 実装ガバナンス | 実装が設計と違っています！ | Phase G、Implementation Governance Model、監督とチェック | 開発チームが独自仕様を選択 | 適合確認の計画 | F3,F6,F7,P1,P5 | 049-togaf-implementation-governance.html |
| 050 | アーキテクチャ契約 | 開発者と設計の約束を交わします！ | Architecture Contract、実装者への伝達、責任と適合 | 仕様変更の責任が曖昧 | 契約・適合基準 | F6,F7,P5 | 050-togaf-architecture-contract.html |
| 051 | アーキテクチャ適合性評価 | ルール違反と例外の違いは何ですか？ | Compliance Assessment、適合レベル、例外、レビュー | 拠点事情から例外を申請 | 適合評価と例外記録 | F6,F7,P1,P5,P8 | 051-togaf-compliance-assessment.html |
| 052 | アーキテクチャ変更管理 | 新しい技術が現れました！ | Phase H、Change Request、変化の監視・判断・関与 | 新規星系の加盟で要件変更 | 変更分類と判断記録 | F3,F7,P6 | 052-togaf-architecture-change.html |
| 053 | 要求変更と新しいADMサイクル | また設計を始める必要がありますか？ | 要求管理、Impact Assessment、変更トリガー、再反復 | 新要求が目標と現状に影響 | 変更影響表・再開判断 | F3,F7,P6,P7 | 053-togaf-requirements-impact.html |
| 054 | アジャイル・デジタル組織とADM | 素早い開発と全体設計は両立できますか？ | Agile、Digital enterprise、iteration、分割、目的別粒度、ガバナンス | 現場が短い周期でサービス改善 | 反復とガバナンスの対応図 | F3,F5,P1,P8 | 054-togaf-agile-digital.html |

### 第9部 横断技法・統合ケース（3話）

| No. | 学習タイトル | 物語風サブタイトル | 学習主題 | 物語の転換点 | 演習・成果物 | 対応単元 | ファイル名 |
|---|---|---|---|---|---|---|---|
| 055 | メタモデル・コンテンツとリポジトリの実践 | 膨大な設計資料を迷子にしません！ | ACF、metamodel、taxonomy、repository、版管理、継続更新、成果物 | 設計状態・承認版が混在 | メタモデルと台帳・成果紐付け | F1,F2,F7,P1,P8 | 055-togaf-repository-content.html |
| 056 | 統合EA判断演習 | 銀河の未来を評議会に提案します！ | 選択肢評価、リスク・要求・価値・ガバナンス、ADM横断 | 予算削減とサービス継続を両立 | 統合意思決定メモ | F1-F8,P1-P8 | 056-togaf-integrated-case.html |
| 057 | FoundationとPractitionerの学習戦略 | 試験に出る考え方を整理します！ | 資格経路、用語・適用、Part 2参照、BoK、試験倫理 | まきが後任へ教材をまとめる | 学習項目の再確認表 | F8,P1-P8 | 057-togaf-certification-study.html |

### 第10部 模擬試験とエピローグ（3話）

| No. | 学習タイトル | 物語風サブタイトル | 学習主題 | 物語の転換点 | 演習・成果物 | 対応単元 | ファイル名 |
|---|---|---|---|---|---|---|---|
| 058 | Foundation総合模擬試験40問 | 基礎知識を最終チェック！ | Part 1形式、6出題カテゴリの配分 | 銀河の新任アーキテクト研修 | 40問＋全選択肢解説 | F1-F8 | 058-togaf-foundation-mock.html |
| 059 | Practitioner総合模擬試験8問 | 最善の判断を選び抜きます！ | Part 2形式、状況判断、5/3/1/0段階得点 | 複数の変革案件を判断 | 8ケース＋段階採点・解説 | P1-P8 | 059-togaf-practitioner-mock.html |
| 060 | シリーズ総括と継続学習 | 馬木まき、銀河の設計は終わりません！ | EAの継続、便益確認、次の反復、学びの総括 | 初期目的と達成結果を照合 | 完成ケースの成果物目録・改善提案 | F1-F8,P1-P8 | 060-togaf-summary.html |


## 5. ケースデータと成果物管理

以下は作成予定。データを作成した時点で架空の単位・定義・初期値・許容範囲を `data/README.md` に記録する。業務／データ／アプリ／技術の関係を追跡可能にし、図表の元データを保持する。

| ファイル | 必須項目の例 | 主参照話 |
|---|---|---|
| stakeholders.csv | ST-ID、役割、関心事、決定権限、関与計画 | 011〜022 |
| objectives.csv | OBJ-ID、目的、測定指標、現状、目標、測定方法 | 001〜021・060 |
| requirements.csv | REQ-ID、要求源、受入条件、優先度、関連OBJ、版、状態 | 022以降 |
| principles.csv | PR-ID、記述、根拠、含意、承認状態 | 012以降 |
| capabilities.csv | CAP-ID、現状態、目標状態、担当、関連OBJ | 025以降 |
| value-streams.csv | VS-ID、段階、開始・終了、能力参照 | 026以降 |
| data-assets.csv | DAT-ID、意味、所有者、分類、関連CAP | 028・031〜036 |
| applications.csv | APP-ID、支援能力、情報ID、連携先、状態 | 034〜041 |
| technology.csv | TEC-ID、技術サービス、関連APP、制約、状態 | 037〜041 |
| gaps.csv | GAP-ID、領域、現状、目標、対象ID、REQ、影響 | 029〜043 |
| risks.csv | RISK-ID、対象、確率・影響の定義、統制、担当、状態 | 020以降 |
| work-packages.csv | WP-ID、対応GAP、依存、価値、コスト、移行状態、承認 | 042〜048 |
| transition-states.csv | TA-ID、適用範囲、導入WP、前提、出口条件 | 045〜048 |
| decisions.csv | DEC-ID、選択肢、根拠、決定者、関連REQ、例外、版 | 016以降 |
| artifacts.csv | ART-ID、成果物種別、フェーズ、状態、版、所有者、承認者、関連ID | 通常全話 |
| change-requests.csv | CR-ID、変更理由、影響REQ/GAP/WP、判断、責任者 | 052〜055 |

必須チェック：主キー一意、参照先存在、依存関係の循環・矛盾検査、要求の追跡、承認状態の遷移、ロードマップと移行状態の整合、計算値の検算。不要な管理データを増やし過ぎず、演習に必要な最小データセットを先に確定。変更後は旧版への参照を明記する。

## 6. 記事の執筆仕様

- 通常回（001〜057、060）：本文3000〜6000字、目標4000〜5000字。58話×3問=174問。模試回058・059は本文文字数の例外、40問・8問。**合計222問**（独自設問）。章末確認を兼ねる通常回でも設問数は3問を基本とする。
- 物語（具体的な課題・条件・転換）→ 馬木まきと支援ナビゲーターの対話 → 専門解説（日本語、主要用語英語併記）→ 自作図表・実務例 → 演習3問（通常回）→ 振り返り・次回への接続。
- 設問は4択中心。正答・誤答すべての選択肢の理由を示す。Practice向けの通常問題は文脈、制約、目的を明記して最善の判断を選べる設計にする。第059話だけ公式試験形式に合わせた段階採点である旨を明記。
- 記事の導入・会話・具体例を定型文の繰り返しにしない。前話の新事実・成果物・問題を次話に反映。用語辞書に表記揺れを記録する。
- 理論の説明・架空例・推奨運用例を明確に区別し、架空組織の手続きをTOGAF必須手順と誤認させない。ADM成果物の標準的例と、状況に応じたテーラリングを分ける。
- 既存シリーズの章立て、吹き出し式HTML、Blogger対応を踏襲。図表はオリジナルのHTML/CSS中心、標準の図版・長文の転載を避ける。用語の出典と学習範囲を都度記録。
- 冒頭コメント：記事番号、投稿タイトル、ファイル名、カスタムパーマリンク、検索向け説明、ラベル、制作状態、学習項目、使用データ、画像案・画像URLを明記。共通ラベルTOGAF、エンタープライズアーキテクチャ、物語で学ぶTOGAF、個別のADMフェーズ等を適切に付す。
- HTMLは `blog/posts/NNN-togaf-*.html` のBlogger貼付用フラグメント。会話CSS `blog/css/blogger-dialogue.css`。見出し階層、alt、スクロール対応表、スマートフォンの可読性を検査。公開前に不要な管理コメントを取り除ける構成にする。

## 7. アイキャッチ・固定目次仕様

- 独自イラストのキャラ設定・表情・色・視線・衣装・AIデザインを先に確定し、2種類の丸アイコンを用意する。デザイン暫定案：濃紺・青・白に銀と金のアクセント、SFの光と星空を活用。既存作品の特定キャラクター・乗り物・武器・ロゴ等のデザインの再現は避ける。
- 全60話で各1枚＋固定ページ専用1枚、計61枚の独立画像を生成。1672×941px前後（基準1672×941）、WebP。画像内は記事番号、主題、必要に応じ副題。番号を固定ページには入れない。
- 保存先：`kotadymo/blog-img/togaf/images/togaf-001.webp` から `togaf-060.webp`、固定ページ `togaf-page.webp`。キャラアイコン `togaf/icon/icon-maki.webp`、`togaf/icon/icon-navi.webp`。
- 画像テキストと人物の頭・髪の重なり、文字のコントラスト、320px幅及び600px幅での判読性を全61枚個別に確認。単に主タイトルを縮めて解決しない。原画を保持して位置修正できるようにする。
- アップロード後、各記事の最初のh2直前にBlogger separator形式でリンク挿入。表示幅600px、max-width:100%、height:auto、altと正確な元寸法属性。URLは `https://raw.githubusercontent.com/kotadymo/blog-img/main/togaf/images/togaf-NNN.webp`。画像実在・番号・形式・サイズ・配置・重複を検査。
- 固定ページ `blog/pages/togaf-series-index.html`：資格概要、連載紹介、学習方法、全10部60話の目次、記事パーマリンク情報、公開済み記事ラベルリンク、専用画像。個別記事URLは公開後に追加し、公開年月を推測しない。Blogger公開は別指示。

## 8. 制作ワークフロー・管理資料

```text
PLAN.md
README.md
blog/
  posts/          # 全60話
  pages/          # 固定目次
  css/
  supplements/    # 用語集、成果物テンプレート等
data/
docs/
  syllabus-mapping.csv
  article-outline.md
  story-bible.md
  editorial-rules.md
  glossary.csv
  writing-progress.md
  question-ledger.csv
  eyecatch-progress.csv
  review/
scripts/
```

1. 公式X2202の最新版とBoKを取得し、逐項マッピング、詳細アウトライン、共通ケース・用語辞書を確定。前提、目標、話数、設問数を監査する。
2. 第001話を試作し、既存シリーズと文章密度・対話・図表・演習・HTML品質を比較。制作ルールを調整して残りを順次執筆。
3. Codexでサブエージェントによる章別の執筆・独立レビューを分担する場合、共通資料を先に固定し、編集対象を分離。主担当は全話を横断的に照合し、前後関係を統合する。
4. 第1稿→全話校閲→修正稿→独立再校閲。公式原典・本文・設問の三方向の監査を実施。問題台帳に設問ID、対象LO、根拠、正答、誤答説明、得点、担当、確認状況を記録。
5. キャラクター試作・統一後に画像を1話1枚個別生成し、進捗CSVとコンタクトシートを更新。画像をGitHubに反映し記事、固定ページに挿入。その後、画像と文章の両方を確認。
6. GitHub mainへの通常コミットを行い、変更差分、検証結果、残存課題、最新コミットを記録。CIの新設は必須としない。最小限必要な再現可能検証スクリプトを用意し、ローカルで実行する。
7. Bloggerへの投稿は別指示。公開用リンク・公式範囲・ライセンス／商標上の注意、メタデータを確認して予約投稿へ。

## 9. 最終品質・完了条件

- 構造：60話の連番・ファイル名・タイトル・メタデータ・パーマリンク・目次が一意、全記事・全設問が存在する。
- 学習範囲：最新版のX2202 EA §3.1/§3.2の全必須LOを逐項検証し、未対応0件。話数対応の存在だけを本文網羅の証拠にしない。実際の節・設問・成果物に証跡を付す。
- 専門内容：定義、ADM各フェーズの目的・入力・出力、依存・反復、内容フレームワーク、ガバナンスと役割の誤り0件。前提依存の判断を一般化しない。公式資料と独自の例を区別する。
- 演習：通常174問、模試Part 1 40問、Part 2 8問、合計222問。全問で正答・採点・根拠・全選択肢解説を独立確認。40問配分8/14/6/4/3/5、8ケースは各5/3/1/0点、全40点、24点基準を検算。試験機密、転載、誤認誘導を禁止。
- 物語：設定、登場人物の権限、既習事項、データ値、成果物の状態・版を横断確認。ケースデータのFK・依存関係・計算を検査。
- 表現：意味のある会話、3000〜6000字目安（模試除く）、平易な解説と必要十分な専門性、読者が判断できる事例。表記揺れ・重複・参照切れをなくす。
- 画像：61枚の実物を目視、600/320pxの比較、番号・テーマ・画像URL・代替テキスト・寸法・ファイル形式を独立確認。
- 公開上の注意：TOGAFはThe Open Groupの商標であり、公式教材・公認研修・合格保証ではない。映画は着想元としてのみ扱い、独自のストーリー・図解・ケース・デザインを制作する。非公式の明記だけで権利処理が済むわけではない。作品名の使用、商標・引用・公開条件は公開前に検討し、必要に応じ独自タイトルへ変更する。
- 第3稿の目標は全60話95点以上。7評価項目について具体的根拠を記録し、未確認項目は加点しない。致命的・重大な指摘が1つでも残る場合は点数に関係なく公開不可。未実施の検査をPASSにしない。

## 10. 現在の制作段階と次工程

2026-12-20時点で、第3稿の全60話・222問の改稿、範囲別独立レビュー、最終QAを完了。対応再採点の記述値は平均85.87点→87.03点、中央値86→87、範囲71–90→72–92点で、95点以上は0/60話。話数範囲ごとに評価者が異なり、001話は変更なしのため既存独立評価を継承した。過去の第2稿集計（平均88.52点）は別評価セットのため直接比較しない。詳細は[第3稿品質評価表](docs/review/third-draft-quality-assessments.csv)、[最終レビュー](docs/review/third-draft-final-review.md)、[改稿報告](docs/review/third-draft-revision-report.md)。

検証結果：

- `python scripts/validate_articles.py --require-all`：60/60記事、222/222問、120用語でPASS。
- `python scripts/validate_planning.py`：131 LO、88内訳、60話、222問、17ケースCSV/101行でPASS。
- `python scripts/audit_quiz_bias.py`：214単一最善解で唯一最長17（7.9%）、唯一最短14（6.5%）；059の段階採点8問は別集計。
- `python scripts/audit_quiz_bias.py --compare-ref a69313549577fb7641e10b54316f9dee0aca9463`：第2稿基準との比較で唯一最長19→17、唯一最短69→14。
- `python scripts/check_all_article_previews.py`：60/60話、320/600/1024pxのプレビュー検査でPASS。
- `git diff --check`：PASS。

残差分を確認後、ユーザー許可済みの`main`への通常コミット・pushを行う。X2202/KLP正規本文は未取得で、Blogger実テーマも未確認。公開ゲートは閉じたままとする。キャラクター画像、アイキャッチ、固定ページの新規作成、Bloggerへの投稿は今回の対象外。

## 11. 第1稿前の制作資料作成記録（2026-12-20）

- [シラバス対応表の利用方法と版管理](docs/syllabus-mapping.md)・[逐項CSV](docs/syllabus-mapping.csv)・[内訳CSV](docs/syllabus-subitems.csv)：131 LO、88内訳、全件担当割当済み。公式最新版の確認ゲートは未完了。
- [全60話詳細アウトライン](docs/article-outline.md)・[設問台帳](docs/question-ledger.csv)：通常174問＋模試48問＝222問の制作枠。
- [共通ケースデータ](data/README.md)・[物語設定](docs/story-bible.md)：17 CSV、101行。
- `python scripts/validate_planning.py`：構造・参照・件数・費用・リスク・依存関係の検証PASS。本文、原典、設問の質は未検証。
- 当時の次工程は第12節へ引き継いだ。第1稿作成前の記録であり、現在の作業状態は第10節を参照。

## 12. 第1稿の執筆準備・第001話試作記録（2026-12-20）

- [AGENTS.md](AGENTS.md)：Codex執筆・校閲・検証・反映手順。
- [編集規約](docs/editorial-rules.md)、[用語辞書](docs/glossary.csv)、[Blogger利用手順](blog/README.md)、[共通テンプレート](blog/templates/article-template.html)、[共通CSS](blog/css/blogger-dialogue.css)。
- [第001話](blog/posts/001-togaf-introduction.html)・[試作レビュー](docs/review/001-pilot-review.md)・[進捗](docs/writing-progress.md)。3問を試作し、設問台帳・LO証跡を更新。
- アイコンは登録済み画像がないため文字バッジ。画像は別工程。公式最新版・正規KLP確認、独立校閲、実Blogger表示確認は未完了。公開ゲートは開いたまま。
- 第1稿作成時点の計画記録。現在は第3稿の改稿・独立レビュー・最終QAを完了し、公開ゲートは閉じたまま（最新状況は第10節）。
