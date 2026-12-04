# Vega：原始導數與一個百分點

波動率20%到21%是增加0.01。

## 先理解這個問題

Vega衡量模型波動參數微小改變的價值影響。雖然名稱沿用希臘字風格，它不是市場上每個波動風險的完整描述：不同履約價、期限與相關結構可能各自改變。工具常報「波動升一點」的Vega，必須先辨認那是一個百分點還是小數1。

## 定義、單位與條件

$$
\nu=\frac{\partial V}{\partial\sigma}=Se^{-qT}\phi(d_1)\sqrt T,\quad \nu_{\mathrm{pp}}=0.01\nu,\quad \delta V\approx\nu\delta\sigma
$$

$T,\sigma>0$，$\sigma$ 採小數年化值；$\nu$ 是波動增加1.0的原始導數，$\nu_{\mathrm{pp}}$ 才對應一個百分點。買權賣權在相同BSM輸入下Vega相同。

## 手算與情境判讀

基準原始Vega約38.6668，所以波動20%升至21%，一階價增約0.386668，不是38.6668。實際重估會因高階波動敏感度而稍有差異。

## 使用邊界與檢查

BSM的單一波動只是局部參數，市場微笑若改變形狀，不能用一個平行Vega完全概括。短期限IV噪音大時，Vega很小，價格微差也可能反解成明顯波動差。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/24.svg" target="_blank" rel="noopener"><img src="assets/figures/24.svg" alt="Vega的百分點單位；原始Vega需乘0.01；Theta另分年與日，Rho另分小數與百分點。" loading="lazy"></a><figcaption>原始Vega需乘0.01；Theta另分年與日，Rho另分小數與百分點。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「Vega的百分點單位」：比較原始導數與每百分點值。 再回答本單元問題：Vega原始值40，波動提高2個百分點，一階變多少？</p></div>

**練習：**Vega原始值40，波動提高2個百分點，一階變多少？

<details><summary>展開解析</summary>

小數波動增加0.02，一階價變約0.8。若工具報每百分點Vega0.4，則乘2得到同樣結果。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py greeks`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Options Industry Council：Understanding Options Greeks](https://www.optionseducation.org/advancedconcepts/understanding-options-greeks)。Greeks是條件敏感度；本課另外明列原始導數、百分點與每日單位，避免工具口徑混用。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
