# 既有遠期的今日價值

新的公平交割價，和舊契約固定價格之間要折現。

## 先理解這個問題

市場變動後，新遠期的交割價會改變，但舊合約的約定價格不會跟著改寫。對多頭而言，可將舊契約和一張相反方向的新遠期組合，得到到期確定價差，再折回今天。這也說明合約的報價與合約價值是不同物件。

## 定義、單位與條件

$$
V_t^{\mathrm{long}}=S_te^{-q\tau}-Ke^{-r\tau}=(F_{t,T}-K)e^{-r\tau},\quad \tau=T-t
$$

$K$ 是舊約交割價，$F_{t,T}$ 是今天相同到期的新遠期價，$\tau\ge0$ 為剩餘年數。公式沿用固定連續率、連續收益與無信用成本假設，單位為每單位標的的今日貨幣。

## 手算與情境判讀

現價100、舊交割價100、無收益、利率3%、剩一年，今日多頭價值約2.9554。新遠期價差約3.0455，是到期金額；若直接把它當今日價值，就漏掉折現。

## 使用邊界與檢查

當資金、擔保及交易對手條件不對稱，簡單單曲線式只是基礎估價。提前終止還需交易雙方確認結清價格、應付費用及付款日，不能把模型值視為保證可成交金額。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/06.svg" target="_blank" rel="noopener"><img src="assets/figures/06.svg" alt="新遠期價差與舊合約現值；交割100、剩一年、3%連續率、無收益；今日值有折現。" loading="lazy"></a><figcaption>交割100、剩一年、3%連續率、無收益；今日值有折現。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「新遠期價差與舊合約現值」：指出兩線為何屬不同日期。 再回答本單元問題：新遠期價差和既有合約今日價值為何不同？</p></div>

**練習：**新遠期價差和既有合約今日價值為何不同？

<details><summary>展開解析</summary>

兩者屬不同日期。指定理想條件下，到期確定價差乘上折現因子才是今日價值。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py forward`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
