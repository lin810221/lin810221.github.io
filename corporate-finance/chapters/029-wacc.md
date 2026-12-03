# WACC的組成與市場權重

企業現金流的必要報酬，是資金來源風險與比例的假設。

## 兩類資本的簡式

$$WACC=\frac{E}{D+E}k_e+\frac{D}{D+E}k_d(1-\tau).$$

$D,E$為同日可比較市場價值，合計正；基礎例要求非負，利息扣抵按時可用。股權率10%、債務5%、債務權重40%、稅20%，WACC7.6%。有特別股或其他工具須另加對應權重與必要率。
## 現金流配對

用未融資FCFF配企業資金成本，不把已扣利息後FCFE再用WACC折。企業資金成本不是董事會希望的最低利潤，也不是舊借款票息；它反映明示風險和市場融資假設。
## 使用目標比例的理由

若未來維持相應目標結構，固定WACC可作近似；目前帳面借款增加不自動證明市場權重固定。完整案例的融資預測和估值的目標市場權重分開，沒有以帳面平衡推導低WACC。
## 常見錯誤

一邊降低成本假設、一邊增加高風險現金流，或用負權益機械算市場權重，都可能失去解釋。報告來源、時點、期間、貨幣、稅及敏感度，不把一個小數當整家公司永遠不變的折現率。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/22.svg" target="_blank" rel="noopener" aria-label="放大WACC權重算術，不是最適槓桿"><img src="assets/figures/22.svg" alt="WACC權重算術，不是最適槓桿。股債成本在圖中刻意固定；真實槓桿會改變風險、成本與稅盾可用性。" loading="lazy"></a><figcaption>股債成本在圖中刻意固定；真實槓桿會改變風險、成本與稅盾可用性。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「WACC權重算術，不是最適槓桿」：指出固定成本曲線不能證明債務越多越好。再回答本單元問題：10%股權、5%債務、40%債權重、稅20%，WACC多少？</p></div>

**練習：**10%股權、5%債務、40%債權重、稅20%，WACC多少？

<details><summary>展開解析</summary>

7.6%，需符合市場權重、風險與稅盾假設。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py wacc`。只驗算明示假設，不連企業帳務、不把虛構預測當正式估值報告。

## 來源與使用邊界

[CFA Institute：Cost of Capital, Advanced Topics](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/cost-capital-advanced-topics)。正式2026參考頁；本課非官方CFA教材，必要報酬仍依估值日及個體假設。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
