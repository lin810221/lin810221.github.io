# 報價清理、校準與估計不確定性

匹配一個中間價，不代表模型已獲市場認證。

## 先理解這個問題

校準前先確認同一時點的買賣報價、是否陳舊、數量與可成交性。反解中間價常方便展示，但寬價差可能對應很大的IV區間。參數估計的誤差也會進一步影響Greeks，應保留資料與模型不確定性，不能只報很多小數位。

## 定義、單位與條件

$$
\sigma_{\mathrm{bid}}=V^{-1}(P_{\mathrm{bid}}),\quad \sigma_{\mathrm{ask}}=V^{-1}(P_{\mathrm{ask}}),\quad \delta\sigma\approx\frac{\delta P}{\nu}
$$

反函數僅在相容歐式條款、有效界限與正Vega下使用；$P_{\mathrm{bid}}\le P_{\mathrm{ask}}$。最後一式是局部線性誤差傳播，不含模型結構錯誤或跨報價相關。

## 手算與情境判讀

若Vega原始值40，價格誤差0.2可能約對應波動誤差0.005，也就是0.5個百分點。當Vega只有2，相同價差可能對應10個百分點，IV小數看似精確卻非常不穩定。

## 使用邊界與檢查

不可先刪掉不喜歡的報價再宣稱模型吻合。清理規則、排除原因、取樣時間與版本需能追溯；本課使用合成價格檢查反解，不宣稱完成真實市場清理或預測。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/27.svg" target="_blank" rel="noopener"><img src="assets/figures/27.svg" alt="低Vega放大反解不確定性；價格誤差0.2除原始Vega，再轉百分點；並非實際市場估計。" loading="lazy"></a><figcaption>價格誤差0.2除原始Vega，再轉百分點；並非實際市場估計。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「低Vega放大反解不確定性」：比較同樣0.2價格誤差的IV影響。 再回答本單元問題：為何深價外近到期IV常不穩定？</p></div>

**練習：**為何深價外近到期IV常不穩定？

<details><summary>展開解析</summary>

Vega可能很小，少量價格噪音會被反解放大；還要檢查價差、最低跳動及報價是否有效。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py iv`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
