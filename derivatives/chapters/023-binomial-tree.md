# CRR多期樹與向後推算

終點付款倒推，並觀察網格收斂。

## 先理解這個問題

多期樹把剩餘期間切成相同小段，用上、下倍率建立可重組的價格狀態。先計最終付款，再把每個節點的兩個子節點價值折現，反覆推回今天。樹上價格是一種離散近似；步數增加通常改善近似，但偶奇步的震盪使單調收斂不是保證。

## 定義、單位與條件

$$
\Delta t=T/N,\quad u=e^{\sigma\sqrt{\Delta t}},\quad d=u^{-1},\quad V_{i,j}=e^{-r\Delta t}[p^*V_{i+1,j+1}+(1-p^*)V_{i+1,j}]
$$

$N\ge1$ 是整數步數，$T>0$、$\sigma>0$，節點股價為 $S_0u^jd^{i-j}$；終點以買權或賣權付款初始化。常數 $q$ 表連續收益，沒有離散現金股利與交易摩擦。

## 手算與情境判讀

以現價與履約價100、一年3%、波動20%計歐式買權，分別比較5、10、25、50、100、200步與BSM解析價約9.4134。應看誤差序列和計算成本，不把單一100步結果當絕對真值。

## 使用邊界與檢查

本課支援至500步並拒絕零波動的樹，零波動改用確定性極限。樹可教提前履約，但尚未建立完整現金股利、路徑依賴或多因子商品引擎。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/18.svg" target="_blank" rel="noopener"><img src="assets/figures/18.svg" alt="CRR網格與解析基準；現價履約100、一年3%、波動20%；樹為近似，美式需逐節點比較。" loading="lazy"></a><figcaption>現價履約100、一年3%、波動20%；樹為近似，美式需逐節點比較。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「CRR網格與解析基準」：比較偶奇步誤差，不只看單一點。 再回答本單元問題：200步一定比100步在每個履約價都更準嗎？</p></div>

**練習：**200步一定比100步在每個履約價都更準嗎？

<details><summary>展開解析</summary>

不保證。格點對齊履約價可能產生偶奇震盪；需要跨網格比較與解析基準，不能只看步數大小。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py binomial`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
