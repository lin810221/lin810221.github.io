# 一期間複製：股票與現金如何合成買權

先逐狀態配付款，再計算今天成本。

## 先理解這個問題

二項模型假設下一期只有上、下兩種股價。若能選出股票數量與現金借貸，使組合在兩個狀態都等於選擇權付款，無套利要求兩者今天價格一致。這個推導不需要知道上漲在真實世界發生的機率，也不是拿歷史平均報酬直接折現。

## 定義、單位與條件

$$
\Delta=\frac{V_u-V_d}{S_u-S_d},\quad B=e^{-r\Delta t}(V_d-\Delta S_d),\quad V_0=\Delta S_0+B
$$

$S_u>S_d>0$ 為下一期兩個股價，$V_u,V_d$ 為同時點契約付款，$B$ 為今日現金；$\Delta t>0$，借貸率相同且可持有分數股，暫無股利與交易成本。

## 手算與情境判讀

設今天100、下一期120或80，履約100買權付款20或0，複製股數0.5。若利率為零，借入40配買50元股票，今天淨成本10；上漲組合60減40為20，下跌40減40為0。

## 使用邊界與檢查

負的現金是借款，不是憑空得到資金。多於可交易獨立風險狀態、借券限制或跳躍都可能使精確複製失效；複製論證依賴具體市場條件，不是所有風險都可消去。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/16.svg" target="_blank" rel="noopener"><img src="assets/figures/16.svg" alt="兩狀態複製樹；利率零、履約100；成本10，兩個終點都精確匹配。" loading="lazy"></a><figcaption>利率零、履約100；成本10，兩個終點都精確匹配。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「兩狀態複製樹」：逐一核對股票與借款能否支付買權。 再回答本單元問題：例子中的10是預期報酬折現出來的嗎？</p></div>

**練習：**例子中的10是預期報酬折現出來的嗎？

<details><summary>展開解析</summary>

不是。它是逐一匹配兩狀態付款的複製成本；這個例子不需要指定真實上漲機率。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py binomial`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
