# Theta、Rho與多因素近似

時間流逝與剩餘時間增加的符號相反。

## 先理解這個問題

Theta一般報曆時前進造成的價值變化，等於剩餘期限導數的相反數；Rho則是對利率的敏感度。市場工具可能採每日Theta、每百分點Rho或不同日數，因此不能只看名稱。多因素同時變動時，一階相加仍有曲率與交叉項誤差。

## 定義、單位與條件

$$
\Theta=-\frac{\partial V}{\partial T},\quad \Theta_{\mathrm{day}}=\Theta/365,\quad \rho=\frac{\partial V}{\partial r},\quad \rho_{\mathrm{pp}}=0.01\rho\\ \delta V\approx\Delta\delta S+\tfrac12\Gamma(\delta S)^2+\nu\delta\sigma+\Theta\delta t+\rho\delta r
$$

原始Theta是每年曆時，$\delta t>0$ 表時間前進；$r$ 為小數連續年率。本課365日換算是明示口徑，估計假設其他輸入不變且 $T,\sigma>0$。

## 手算與情境判讀

若年Theta為負5，每日近似負0.01370；若原始Rho50，利率升1個百分點，一階價增0.5。這兩項應和實際完整重估比較，不能把每日值再除365。

## 使用邊界與檢查

時間耗損不代表所有選擇權在所有條件下Theta必為負，深價內、收益與利率可能改變符號。到期折點、跳空或大幅波動變化時，局部近似不能替代情境重估。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/24.svg" target="_blank" rel="noopener"><img src="assets/figures/24.svg" alt="Vega的百分點單位；原始Vega需乘0.01；Theta另分年與日，Rho另分小數與百分點。" loading="lazy"></a><figcaption>原始Vega需乘0.01；Theta另分年與日，Rho另分小數與百分點。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「Vega的百分點單位」：比較原始導數與每百分點值。 再回答本單元問題：剩餘期限減一天，應如何使用年Theta？</p></div>

**練習：**剩餘期限減一天，應如何使用年Theta？

<details><summary>展開解析</summary>

曆時增加一天，近似乘正的年分之一，即年Theta除365；Theta本身已含相反的期限導數符號。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py pde`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Options Industry Council：Understanding Options Greeks](https://www.optionseducation.org/advancedconcepts/understanding-options-greeks)。Greeks是條件敏感度；本課另外明列原始導數、百分點與每日單位，避免工具口徑混用。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
