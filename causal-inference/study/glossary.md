# 因果推論中英名詞

## 因果問題 · Causal question

比較明確介入策略下結果的問題。

## 描述 · Description

整理觀察資料分布，不自動加入介入意義。

## 預測 · Prediction

由已見資訊估結果，不等於主動改變的效果。

## 介入 · Intervention

替換某個生成機制或設定一種策略。

## 處置 · Treatment

研究比較的策略或行動，需定義版本與時間。

## 結果 · Outcome

處置後關心的量，需有單位、時間窗和量測規格。

## 目標族群 · Target population

希望因果對比代表的單位集合。

## 潛在結果 · Potential outcome

某單位在指定策略下的結果。

## 反事實 · Counterfactual

與實際處置不同的策略所對應結果。

## 觀察結果 · Observed outcome

實際策略下可見的那一格結果。

## 個體效果 · Individual treatment effect

同一人的兩格潛在結果之差，通常不可同時觀察。

## 估計目標 · Estimand

資料前先定義想知道的參數。

## 估計器 · Estimator

將有限資料映成估計值的程序。

## 識別 · Identification

在假設下目標由可觀察分布唯一決定。

## 點識別 · Point identification

觀察分布和假設決定唯一參數值。

## 部分識別 · Partial identification

只決定一組允許值或界限。

## ATE · Average treatment effect

目標族群的平均處置效果。

## ATT · Average treatment effect on treated

實際接受者族群的平均效果。

## ATC · Average treatment effect on controls

實際未接受者族群的平均效果。

## CATE · Conditional average treatment effect

指定基線層的平均效果。

## ATO · Average treatment effect in overlap population

以兩臂重疊程度定義目標的平均效果。

## LATE · Local average treatment effect

有效工具下受工具改變接受的族群平均效果。

## 有限樣本oracle · Finite-sample oracle

合成世界可用完整兩格計算的樣本真值。

## 超母體 · Superpopulation

描述反覆抽樣來源的族群分布。

## 一致性 · Consistency

實際接受某明列策略時，觀察結果對應其潛在結果。

## 處置版本 · Treatment version

內容、強度、時點或執行方式的不同策略。

## 可交換性 · Exchangeability

分派不再提供潛在結果分布的額外資訊。

## 條件可交換 · Conditional exchangeability

給定合適基線後的可交換性。

## 無混淆 · Unconfoundedness

常用於表達適當可交換性等識別條件。

## 混淆 · Confounding

觀察比較受共同原因等非因果路徑影響。

## 未測混淆 · Unmeasured confounding

關鍵共同原因未被可用資料處理。

## 正值性 · Positivity

目標歷史內各比較策略有足夠分派支持。

## 共同支撐 · Common support

目標比較所需兩種處置皆可觀察的範圍。

## 實務重疊不足 · Practical nonoverlap

有限資料中某些比較非常稀少。

## 結構性不支持 · Structural nonpositivity

制度或機制使某策略在該區不可能。

## SUTVA · Stable unit treatment value assumption

常見表述包括處置版本與無干擾要求。

## 干擾 · Interference

一人的結果受他人處置配置影響。

## 外溢 · Spillover

處置透過其他單位或環境影響結果。

## 暴露映射 · Exposure mapping

將他人配置簡化成宣告的相關摘要。

## 部分干擾 · Partial interference

假設群內可互相影響、群間沒有。

## SCM · Structural causal model

用結構方程和外生變數描述生成與介入。

## DAG · Directed acyclic graph

表達宣告因果方向的有向無環圖。

## 節點 · Node

圖中的變數。

## 箭頭 · Directed edge

宣告某變數對另一變數有直接因果作用。

## 父節點 · Parent

直接指向某節點的原因變數。

## 祖先 · Ancestor

可沿有向路徑到達該節點的上游節點。

## 後代 · Descendant

可由某節點沿有向路徑到達的下游節點。

## 鏈 · Chain

箭頭連續向前的路徑結構。

## 叉 · Fork

中間共同原因向兩側發散的結構。

## 碰撞點 · Collider

路徑中兩側箭頭同時指入的節點。

## 中介 · Mediator

位於處置影響結果的機制路徑。

## 路徑 · Path

沿相鄰邊連結的節點序列。

## 後門路徑 · Backdoor path

從處置端以入邊開始的非因果比較路徑。

## d-separation · d-separation

給定條件集合下，圖上所有路徑被阻斷的規則。

## Markov性 · Causal Markov property

圖上阻斷能連到相應條件獨立的模型條件。

## Faithfulness · Faithfulness

反向由獨立資訊推圖時常需的額外限制。

## Markov等價 · Markov equivalence

不同圖具有相同條件獨立限制。

## Moral graph · Moral graph

連接共同子節點父母後的無向圖，用於阻斷計算。

## 後門準則 · Backdoor criterion

傳統有效調整集合的圖上充分條件。

## 前門準則 · Frontdoor criterion

特定中介圖下可繞過某類未測混淆的條件。

## do運算 · do operator

表示主動替換生成機制的介入記號。

## 截斷分解 · Truncated factorization

介入後移除被替換分派因子的分解。

## do-calculus · do-calculus

依圖條件進行觀察與介入查詢轉換的規則。

## 隨機分派 · Random assignment

按已知或明列隨機規則配置處置。

## 隨機抽樣 · Random sampling

從目標或來源族群按抽樣設計選單位。

## 完全隨機化 · Complete randomization

固定處置人數的等機率分派。

## Bernoulli分派 · Bernoulli assignment

各單位依指定機率獨立分派。

## 區集 · Blocking

在事前基線層內進行分派。

## 配對隨機化 · Paired randomization

小區集內依配對規則隨機分派。

## 群集實驗 · Cluster randomized trial

以整群作分派單位。

## ITT · Intention-to-treat effect

比較被分派到兩種策略的效果。

## 不遵從 · Noncompliance

實際接受與分派策略不一致。

## 每方案效果 · Per-protocol effect

遵循明列策略下的效果，需額外識別。

## 尖銳虛無 · Sharp null

每一位個體效果都為指定值的虛無。

## 平均虛無 · Average-effect null

只限制平均效果的較弱虛無。

## 隨機化檢定 · Randomization test

使用合法分派分布檢查統計量。

## 雙尾p值 · Two-sided p-value

在虛無和設計下至少同樣極端的機率。

## Neyman變異 · Neyman variance

隨機化效果估計的設計變異框架。

## 標準誤 · Standard error

指定估計程序的抽樣標準差估計。

## 信賴區間 · Confidence interval

具有重複程序覆蓋意義的區間。

## 點態區間 · Pointwise interval

針對單一參數或時間點的區間。

## 同時信賴帶 · Simultaneous band

對整組參數共同覆蓋的推論。

## MDE · Minimum detectable effect

指定設計和power下可分辨的效果尺度。

## 檢定力 · Power

指定替代效果下拒絕虛無的機率。

## Bootstrap · Bootstrap

按合適抽樣單位有放回重抽並重算程序。

## 多重比較 · Multiplicity

同時或選擇性檢查多個目標造成的錯誤率問題。

## FWER · Family-wise error rate

一組比較至少出現一次假陽性的機率。

## FDR · False discovery rate

與拒絕集合中假發現比例相關的控制目標。

## g公式 · g-formula

在識別條件下以觀察條件分布表示策略結果。

## g計算 · g-computation

估條件模型後按目標分布平均的估計程序。

## 標準化 · Standardization

把各條件結果依共同目標分布平均。

## 交互作用 · Interaction

效果隨另一個特徵或處置而改變的模型項。

## 壞控制 · Bad control

對當前因果目標不適合的條件變數。

## 代理變數 · Proxy variable

用來反映未直接測得特徵的不完全量測。

## 傾向分數 · Propensity score

給定基線後接受處置的機率。

## 平衡分數 · Balancing score

給定後可平衡已測基線分布的分數。

## SMD · Standardized mean difference

以明列參考尺度比較基線均值差。

## Caliper · Caliper

匹配可接受的最大距離。

## 近鄰配對 · Nearest-neighbor matching

為處置者尋找距離最近的對照。

## 有放回匹配 · Matching with replacement

允許同一對照被多次使用。

## 分層估計 · Subclassification

在層內比較後依目標權重平均。

## 修剪 · Trimming

排除某些區域，通常改變目標族群。

## 裁切 · Clipping or truncation

限制機率或權重，改變估計程序。

## IPW · Inverse probability weighting

用機率倒數構造明列的目標比較。

## HT · Horvitz–Thompson estimator

以原樣本數平均逆機率貢獻的形式。

## Hájek · Hájek estimator

以各組權重總和歸一化的比例估計。

## 穩定化權重 · Stabilized weight

使用明列分子機率調整的權重。

## ESS · Effective sample size

權重集中度診斷，不是通用自由度。

## 重疊權重 · Overlap weight

強調兩種處置都較可能的基線區域。

## AIPW · Augmented inverse probability weighting

結果模型差與加權殘差組成的估計。

## 雙重穩健 · Double robustness

在指定模型結構下至少一個nuisance正確可支持一致性。

## Nuisance · Nuisance function

為估目標需先學習但本身非主要目標的函數。

## 影響函數 · Influence function

描述估計對分布局部擾動的一階行為。

## 正交分數 · Orthogonal score

對nuisance局部擾動的一階敏感度消去的分數。

## 交叉擬合 · Cross-fitting

以其他折訓練後產生本折估計所需預測。

## 資料洩漏 · Data leakage

不應可用的保留或未來資訊進入模型選擇與訓練。

## DML · Double machine learning

結合正交分數與樣本切分的推論策略。

## PLR · Partially linear regression

部分線性結構，異質效果下斜率未必是ATE。

## IRM · Interactive regression model

允許處置兩臂條件均值不同的因果估計框架。

## 因果森林 · Causal forest

估異質效果的一類樹模型，需相應誠實與推論條件。

## 政策價值 · Policy value

明列規則下的平均結果或淨效益。

## DiD · Difference-in-differences

兩組變化之差，在平行反事實等條件下識別效果。

## 平行趨勢 · Parallel trends

未處置反事實變化在適當比較間一致的限制。

## 預期效果 · Anticipation

正式處置前已因預期而改變結果。

## 事件時間 · Event time

相對首次處置起點的時間。

## 交錯實施 · Staggered adoption

不同群組在不同時點開始持續處置。

## 群組時間ATT · Group-time ATT

特定開始群組在特定時間的處置效果。

## TWFE · Two-way fixed effects

組別與時間固定效果模型，係數平均意義需核對。

## 負權重 · Negative regression weight

殘差化造成的代數比較權重，非負抽樣機率。

## Never-treated · Never-treated group

相關觀察期間沒有接受處置的比較群。

## Not-yet-treated · Not-yet-treated group

當前仍未接受且需排除預期影響的比較群。

## RDD · Regression discontinuity design

依門檻附近反事實連續性作局部識別。

## Running variable · Running variable

決定門檻資格的連續或離散分數。

## Sharp RD · Sharp RD

處置由門檻完全決定的設計。

## Fuzzy RD · Fuzzy RD

門檻只使接受機率跳躍的設計。

## 帶寬 · Bandwidth

局部估計使用的門檻距離範圍。

## 核權重 · Kernel weight

依距離給局部觀察的權重。

## 局部線性 · Local linear regression

在鄰域內以各側直線估門檻極限。

## RBC · Robust bias correction

把平滑偏差及其估計不確定性納入推論。

## IV · Instrumental variable

以額外分派機制識別特定處置效果的變數。

## 排除限制 · Exclusion restriction

工具不繞過指定處置直接影響結果。

## 第一階段 · First stage

工具對實際接受的關係或預測模型。

## Reduced form · Reduced form

工具對結果的觀察比較。

## Wald比率 · Wald ratio

結果reduced form除以接受第一階段。

## Complier · Complier

因工具由低轉高而由不接受變接受者。

## Always-taker · Always-taker

兩種工具狀態下都接受者。

## Never-taker · Never-taker

兩種工具狀態下都不接受者。

## Defier · Defier

接受方向與指定工具單調方向相反者。

## 單調性 · Monotonicity

對工具影響接受方向的個體限制。

## 2SLS · Two-stage least squares

先投影到工具空間再估結構點係數。

## 弱工具 · Weak instrument

接受分派資訊不足而使通常IV近似脆弱的情況。

## 固定效果 · Fixed effect

吸收指定加法不變差異的模型項。

## 嚴格外生 · Strict exogeneity

誤差對整段解釋變數歷史的條件限制。

## ITS · Interrupted time series

以干預前後趨勢結構比較的設計。

## 合成控制 · Synthetic control

用供體權重構造處置單位反事實路徑。

## 供體 · Donor

用於建立合成比較的未處置單位。

## RMSPE · Root mean squared prediction error

指定時段預測誤差平方平均後開根。

## Placebo · Placebo analysis

在不應有指定作用的單位、時點或結果檢查設計。

## 逐時可交換 · Sequential exchangeability

每次處置給定當時適當歷史後的可交換性。

## 時變混淆 · Time-varying confounding

隨時間改變且可受先期處置影響的共同原因。

## 動態策略 · Dynamic regime

依當時可用歷史決定後續處置的規則。

## MSM · Marginal structural model

描述策略潛在結果邊際均值的模型。

## IPCW · Inverse probability of censoring weighting

在適當失訪條件下使用觀察機率權重。

## TMLE · Targeted maximum likelihood estimation

一類目標化更新估計方法，本課未實作完整程序。

## CDE · Controlled direct effect

固定中介值下的處置效果。

## NDE · Natural direct effect

在明列天然基準中介下的直接對比。

## NIE · Natural indirect effect

在明列處置基準下改變天然中介的對比。

## 跨世界條件 · Cross-world assumption

接合不同處置世界反事實所需的限制。

## 中介公式 · Mediation formula

在額外識別條件下表示天然嵌套平均的公式。

## 介入式中介 · Interventional mediation

以明列中介分布介入重新定義機制問題。

## 目標試驗 · Target trial

希望以觀察研究模擬的明確比較規格。

## 時間零 · Time zero

資格、策略起點與追蹤對齊的起始時刻。

## Immortal time · Immortal time

依未來接受分組時必須先存活或留存的錯置時間。

## MAR · Missing at random

給定適當已觀察資訊後的缺失可忽略條件。

## MNAR · Missing not at random

缺失仍依未觀察資訊而不能用通常MAR處理。

## 選樣偏差 · Selection bias

納入或保留機制造成的比較偏差。

## 移植 · Transportability

將來源效果在條件下轉到另一目標族群。

## 外部效度 · External validity

研究結果對其他族群、策略或環境的適用性。

## OVB · Omitted variable bias

指定模型遺漏結果相關共同變數造成的係數偏離。

## 部分R平方 · Partial R-squared

加入變數對剩餘平方誤差的相對改善。

## 敏感度 · Sensitivity analysis

量化明列假設偏離如何改變結論。

## E-value · E-value

指定RR偏差框架下的未測關聯強度尺度。

## 偏差因子 · Bias factor

在明列強度限制下界定可能混淆幅度的量。

## Manski界 · Manski-type bounds

以有限結果範圍限制未知反事實的部分識別。

## 負向控制 · Negative control

以應不受指定作用的比較診斷某類偏差。

## 因果發現 · Causal discovery

在明列結構假設下由資料探索圖或等價類。

## 識別區間 · Identification interval

觀察分布與假設容許的參數區域。

## 可重現性 · Reproducibility

保留資料與程序使相同計算可被核對。

## SHA-256 · SHA-256

檔案一致性雜湊，不是因果假設證明。

## CausalBench · CausalBench

本課原創合成資料、設計反例與估計驗證專題。
