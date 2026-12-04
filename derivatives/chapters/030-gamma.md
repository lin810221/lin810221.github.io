# Gamma：斜率會如何改變

二階項解釋大幅價格變動的近似殘差。

## 先理解這個問題

Gamma是Delta對標的價格的導數，也就是價值曲線的曲率。普通買權與賣權多頭在BSM下有正Gamma，空頭則為負；短Gamma部位可能在上漲後需要買、下跌後需要賣。這不是交易心理問題，而是維持方向中性的數量需求。

## 定義、單位與條件

$$
\Gamma=\frac{e^{-qT}\phi(d_1)}{S\sigma\sqrt T},\quad \delta V\approx\Delta\delta S+\frac12\Gamma(\delta S)^2
$$

$\phi$ 是標準常態密度，$S,T,\sigma>0$；Gamma單位為價值對價格平方。此展開只改標的且忽略更高階項，並未包含波動、時間或利率改變。

## 手算與情境判讀

基準Gamma約0.0193334，若標的漲10，二階項約0.96667；只用Delta會漏掉這部分曲率。用完整BSM重估檢查誤差，才能知道二階近似對該幅度是否足夠。

## 使用邊界與檢查

接近到期與價平時曲率可能集中，固定頻率調倉更難跟上。正Gamma並非免費，往往搭配權利金成本與時間耗損；不能從曲率正號推論策略一定賺錢。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/23.svg" target="_blank" rel="noopener"><img src="assets/figures/23.svg" alt="Gamma讓Delta隨現價改變；相同BSM買權賣權Gamma一致，短倉反號；不是無成本收益。" loading="lazy"></a><figcaption>相同BSM買權賣權Gamma一致，短倉反號；不是無成本收益。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「Gamma讓Delta隨現價改變」：找出曲率最集中的價位。 再回答本單元問題：Gamma乘上價格變動平方時，為何有一半？</p></div>

**練習：**Gamma乘上價格變動平方時，為何有一半？

<details><summary>展開解析</summary>

來自二階Taylor展開係數；漏掉一半會把指定二階近似算成兩倍。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py greeks`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[Options Industry Council：Understanding Options Greeks](https://www.optionseducation.org/advancedconcepts/understanding-options-greeks)。Greeks是條件敏感度；本課另外明列原始導數、百分點與每日單位，避免工具口徑混用。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
