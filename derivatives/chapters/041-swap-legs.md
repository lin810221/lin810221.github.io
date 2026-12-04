# 利率交換的固定腿與浮動腿

交換的是付款規則，不一定交換名目本金。

## 先理解這個問題

普通同幣別利率交換約定一方支付固定利息、另一方支付參考浮動利息。名目本金通常作為計息基準而不實際交換；浮動腿的重設、觀察與付款日由契約決定。隔夜複利與期初重設的單一期間利率不同，不能只因都叫浮動就共用一條簡化付款式。

## 定義、單位與條件

$$
X_i^{\mathrm{receive\ fixed}}=N\alpha_i(K-L_i)
$$

$N\ge0$ 是名目，$\alpha_i>0$ 是該期契約日數年分，$K$ 是固定年率，$L_i$ 是已按契約確定的該期浮動年率；付款在第 $i$ 期末。未重設的未來 $L_i$ 不能當已知現金。

## 手算與情境判讀

設名目100、半年年分0.5、固定4%、已重設浮動5%，收固定付浮動的一期付款是負0.5。這是該期結算額，不是今天整張交換的價值，未來期仍須估計與折現。

## 使用邊界與檢查

實際交換另涉及基準、假日、回看、複利與擔保條款。固定收益課深入曲線與日數，本課補足必要定義，再把重點放在衍生風險與重估，不把交換當成保證固定價格的存款。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/31.svg" target="_blank" rel="noopener"><img src="assets/figures/31.svg" alt="交換兩腿的一期付款；半年年分0.5、利率已確定；不是今天整張交換的價值。" loading="lazy"></a><figcaption>半年年分0.5、利率已確定；不是今天整張交換的價值。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「交換兩腿的一期付款」：按收固定方向判斷符號。 再回答本單元問題：收固定4%、付已重設5%，半年100名目要收還是付？</p></div>

**練習：**收固定4%、付已重設5%，半年100名目要收還是付？

<details><summary>展開解析</summary>

支付0.5；負號代表付出。同一筆不能再當今天價值，因為付款日與其他未來期尚未處理。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py swap`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
