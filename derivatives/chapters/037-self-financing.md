# 自籌資金的避險帳簿

買入股票需要現金，負現金代表明示借款。

## 先理解這個問題

討論選擇權賣方的Delta避險時，常只寫股票部位而漏掉借款。自籌策略要求調倉由現有組合與借貸帳戶支付，不在表外任意加錢。自籌不代表沒有融資，也不代表銀行一定提供額度；它只是會計上沒有額外外部注資的模型條件。

## 定義、單位與條件

$$
B_0=C_0-\Delta_0S_0-c_0,\quad W_0=B_0+\Delta_0S_0-C_0=-c_0
$$

$C_0$ 是賣出一單位歐式買權收取的權利金，$\Delta_0$ 是買入股票量，$c_0\ge0$ 是初始交易費。$B_0<0$ 明確代表借款，$W_0$ 是資產減選擇權義務的淨值。

## 手算與情境判讀

基準權利金9.4134、Delta0.598706、現價100，零費時現金約負50.4572，而非正9.4134。加入股票交易費率0.25%，初始費約0.149677，淨值因此是負0.149677。

## 使用邊界與檢查

本課案例假設可按同一3%利率無限借貸，並在結果顯示最大假設借款；沒有假裝已確認信用額度。若現實融資不足，需改用有資金限制策略，不能照原模型繼續交易。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/28.svg" target="_blank" rel="noopener"><img src="assets/figures/28.svg" alt="初始避險現金不是權利金本身；寫一單位買權並買Delta股；負現金是明示假設借款。" loading="lazy"></a><figcaption>寫一單位買權並買Delta股；負現金是明示假設借款。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「初始避險現金不是權利金本身」：核對股票成本超過權利金的差額。 再回答本單元問題：收了9.4權利金，為何避險帳戶還會借50以上？</p></div>

**練習：**收了9.4權利金，為何避險帳戶還會借50以上？

<details><summary>展開解析</summary>

買入約0.599單位、每單位100的股票需約59.9，超過收到權利金；差額是借款，費用還會增加需求。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py hedge`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
