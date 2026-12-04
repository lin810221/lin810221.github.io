# 案例部位：同預算、不同現金輪廓

先核對自籌資金，再比較剩餘。

## 長債集中

用全部初始預算買五年4%年息債，單位數按市場模型價格縮放。價格不是面額，因此不能直接拿預算除100當股數。每期票息及末期本金按縮放後單位完整列出，不額外假設免費借入部位。
## 現值加一階配對

負債現值 $V_L$、連續期間 $D_L$，以一年與五年零息的市值 $V_1,V_5$配對：

$$V_5=\frac{V_L(D_L-1)}4,\qquad V_1=V_L-V_5.$$

要求長倉解時 $1\leq D_L\leq5$。若負債現值100、期間3，兩端各50市值；轉成到期面額還需分別除相應因子。
## 現金配對

每個年末買恰好支付負債的零息面額，逐年現金完全一致。初始成本自然等於負債現值；不需要把不足額資金或融資藏到其他欄位，亦沒有在中途重投資來補差。
## 尚未計入的現實

案例允許可分割的理論零息、無違約、成本和資金限制，負債確定且同幣別。真實市場最小單位、工具可得性、信用及責任不確定都需另處理。期間配對策略不是一般多節點最適化，也沒有聲稱對所有曲線免疫。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/56.svg" target="_blank" rel="noopener" aria-label="放大同預算三策略，不同現金輪廓"><img src="assets/figures/56.svg" alt="同預算三策略，不同現金輪廓。上斜曲線同初始現值；現金配對直接按五期責任配置。" loading="lazy"></a><figcaption>上斜曲線同初始現值；現金配對直接按五期責任配置。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「同預算三策略，不同現金輪廓」：找出哪個策略每年恰好等於責任。再回答本單元問題：VL100、DL3，一年五年零息配現值及一階，各需多少市值？</p></div>

**練習：**VL100、DL3，一年五年零息配現值及一階，各需多少市值？

<details><summary>展開解析</summary>

各50；到期面額需再除該日期DF，不是直接各50面額。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py matching`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
