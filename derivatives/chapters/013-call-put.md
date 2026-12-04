# 買權與賣權的到期付款

把價內、價平、價外連到真正的收付。

## 先理解這個問題

買權給買方以履約價買入的權利，賣權給買方以履約價賣出的權利。價內只是立即履約有正付款，不等於扣完權利金後獲利。歐式只能在到期行使，美式可在契約允許的較早日期行使；國家名稱不是交易所在地的限制。

## 定義、單位與條件

$$
C_T=\max(S_T-K,0),\qquad P_T=\max(K-S_T,0)
$$

$S_T\ge0$ 為到期結算價，$K\ge0$ 為履約價，這裡均為一單位多頭付款。空頭取相反號，實際現金再乘契約乘數與口數；尚未計先前權利金、利息或費用。

## 手算與情境判讀

履約價100，終價120時買權付20、賣權付0；終價80時相反。終價100兩者付款都是0，但到期前仍可能有時間價值，不能把今天也直接估成零。

## 使用邊界與檢查

標的價格與結算價算法不一定相同，實物交割還涉及交付義務。到期付款圖只回答終點問題，不能用它判斷美式提前履約、今日賣價或中途保證金。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/10.svg" target="_blank" rel="noopener"><img src="assets/figures/10.svg" alt="買權與賣權的到期付款；只畫到期付款，未扣權利金、費用或利息。" loading="lazy"></a><figcaption>只畫到期付款，未扣權利金、費用或利息。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「買權與賣權的到期付款」：沿履約價100找出兩個折點。 再回答本單元問題：價內買權一定獲利嗎？</p></div>

**練習：**價內買權一定獲利嗎？

<details><summary>展開解析</summary>

不一定。若到期付款20，但已付權利金及其資金成本超過20，淨損益仍為負。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py payoff`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[OCC：Characteristics and Risks of Standardized Options](https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document)。2026-12-04核對官網當前列示的June 2024 ODD，未虛構2026新版；美國標準化選擇權制度不能直接套用其他市場。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
