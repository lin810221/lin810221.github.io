# CAPM與股權必要報酬

股東要求的報酬不同於公司支付的票息。

## 基礎CAPM

$$k_e=r_f+\beta_L ERP.$$

$k_e$為同期間股權必要報酬、$\beta_L$是對明示市場的槓桿beta。無風險2%、ERP5%、beta1.2，必要報酬8%。這是模型條件，不表示該公司下一年必定賺8%或股東只需這項風險摘要。
## beta的來源

$$\beta=\frac{\operatorname{Cov}(R_i,R_m)}{\operatorname{Var}(R_m)}.$$

市場變異須正，資料需同期間、幣別及分配口徑。共變異0.024、市場變異0.02，beta1.2。窗口、頻率、基準與公司業務或融資變動會改估計，不能拿精確小數當固定物理常數。
## 其他風險的處理

規模、國家或特定風險調整有不同方法和爭議，需說明機制、來源及是否已反映在現金流或其他項。不能用任意加碼來吸收所有不確定性，又稱數字完全客觀。
## 私有企業與新業務

沒有交易價格時可研究可比企業及業務風險，但權利、流動性、控制及融資條件不同。估計要有可追溯程序，不能只因未上市就一律套固定折價或高率。本課示範定義，不提供特定公司的正式必要報酬認定。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/20.svg" target="_blank" rel="noopener" aria-label="放大去槓桿與再槓桿"><img src="assets/figures/20.svg" alt="去槓桿與再槓桿。Hamada簡化假設債務beta為0、稅盾等條件；不是所有信用狀態均成立。" loading="lazy"></a><figcaption>Hamada簡化假設債務beta為0、稅盾等條件；不是所有信用狀態均成立。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「去槓桿與再槓桿」：解釋為何營運風險相同而股權beta上升。再回答本單元問題：2%無風險、ERP5%、beta1.2，股權率多少？</p></div>

**練習：**2%無風險、ERP5%、beta1.2，股權率多少？

<details><summary>展開解析</summary>

8%；與借款票息不同，亦不是實際收益保證。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py capm`。只驗算明示假設，不連企業帳務、不把虛構預測當正式估值報告。

## 來源與使用邊界

[CFA Institute：Cost of Capital, Advanced Topics](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/cost-capital-advanced-topics)。正式2026參考頁；本課非官方CFA教材，必要報酬仍依估值日及個體假設。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
