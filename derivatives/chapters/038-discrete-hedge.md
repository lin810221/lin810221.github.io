# 離散調倉的逐期現金與損益

用帳簿恆等式抓出漏算利息或重複費用。

## 先理解這個問題

離散避險在每個觀察點先讓原現金計息，再按當時價格調倉。股票漲跌損益由期初持股承擔，選擇權價變則是賣方義務變化。把每個項目拆開，才能分辨結果來自方向、曲率、融資還是費用，而不是只看終點餘額。

## 定義、單位與條件

$$
B_i=B_{i-1}e^{r\Delta t}-(\Delta_i-\Delta_{i-1})S_i-c_i,\quad W_i=B_i+\Delta_iS_i-C_i\\ W_i-W_{i-1}=B_{i-1}(e^{r\Delta t}-1)+\Delta_{i-1}(S_i-S_{i-1})-(C_i-C_{i-1})-c_i
$$

$B$ 為可正可負的現金，$\Delta$ 為股數，$C$ 為買權義務，$c_i\ge0$ 為交易費。式子適用到期結算前節點，無股利；終點要清股並支付履約付款。

## 手算與情境判讀

若期初現金負50、年率3%、間隔一個月，利息約負0.12516。即使股票與選擇權價差表面抵銷，這筆利息仍應進入淨值，不能因避險名稱而忽略。

## 使用邊界與檢查

HedgeBench每筆列期初持股、利息、買權標記、交易、費用和期末淨值，並保存恆等式殘差。到期後股份與義務都歸零，現金才是最終損益；這不同於把未平倉市值當成已到手收益。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/29.svg" target="_blank" rel="noopener"><img src="assets/figures/29.svg" alt="離散自籌帳簿的時序；無股利、同借貸率；到期另清股與支付履約款。" loading="lazy"></a><figcaption>無股利、同借貸率；到期另清股與支付履約款。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「離散自籌帳簿的時序」：找出利息與持股價格損益的發生順序。 再回答本單元問題：為何股票價變乘期初持股，不乘調倉後持股？</p></div>

**練習：**為何股票價變乘期初持股，不乘調倉後持股？

<details><summary>展開解析</summary>

該期價格變動發生時持有的是期初部位；調倉在期末觀察價執行，用期末持股會引入不符合實際時序的損益。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py hedge`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
