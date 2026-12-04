# 跨式、勒式與波動交易

方向接近中性仍可能有強烈時間與波動風險。

## 先理解這個問題

買進同履約價、同到期的買權與賣權構成多頭跨式，期待足夠大的雙向變動。勒式使用不同履約價，通常降低初始支出但增加跨過損益平衡的距離。短跨式可能經常收小額權利金，卻在跳躍時出現巨大損失，不能用勝率取代損益分布。

## 定義、單位與條件

$$
X_T^{\mathrm{straddle}}=|S_T-K|,\quad \Pi_T=|S_T-K|-(C_0+P_0)e^{rT}
$$

$K$ 是共同履約價，$C_0+P_0$ 是兩腿初始支出；假設歐式、無股利且乘數1。若令到期成本為 $D_T$，損益平衡為 $K\pm D_T$，下側需在非負價格範圍內。

## 手算與情境判讀

履約100、兩腿合計成本16、不計利息，終價116或84才平衡；終價110雖上漲10，仍損6。若到期前隱含波動率上升，部位價值可能改變，但不是單由最終絕對價差決定。

## 使用邊界與檢查

「未來會波動」不等於買跨式有利，因價格可能已包含更高隱含波動。比較須對齊隱含與實現波動、持有期間、調倉成本與跳躍，不用某次大行情推論長期策略。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/15.svg" target="_blank" rel="noopener"><img src="assets/figures/15.svg" alt="垂直價差與跨式的付款輪廓；同到期歐式、每腿一單位；淨利還需扣權利金與資金成本。" loading="lazy"></a><figcaption>同到期歐式、每腿一單位；淨利還需扣權利金與資金成本。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「垂直價差與跨式的付款輪廓」：先列各腿，再辨識上界與折點。 再回答本單元問題：看對有大波動，跨式為何還可能虧？</p></div>

**練習：**看對有大波動，跨式為何還可能虧？

<details><summary>展開解析</summary>

實現變動可能仍不足以補償已付權利金及成本；到期前又受時間與隱含波動改變影響。

</details>

## 來源與適用範圍

[OCC：Characteristics and Risks of Standardized Options](https://www.theocc.com/company-information/documents-and-archives/options-disclosure-document)。2026-12-04核對官網當前列示的June 2024 ODD，未虛構2026新版；美國標準化選擇權制度不能直接套用其他市場。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
