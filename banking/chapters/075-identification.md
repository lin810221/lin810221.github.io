# 政策反應、共同衝擊與因果

先後或相關不等於政策效果。

## 先理解這個問題

央行常在通膨、需求或金融條件改變後調整政策，所以政策與後續結果有內生關係。若升息和放款增加同時出現，可能是強需求讓兩者都增加。識別政策效果需要可信比較、預期資訊及對其他衝擊的處理，而不是只畫兩條線。

## 定義、單位與條件

$$
Y_t=\beta\,\mathrm{Policy}_t+\gamma X_t+u_t
$$

這是研究問題的回歸表示，不保證估得 $\beta$ 有因果意義；若政策與誤差相關，普通回歸可能有偏。$X_t$ 的選擇需依機制，不能盲目控制所有變數或政策後結果。

## 手算與情境判讀

研究者可探討宣布前後的意外變動、制度差異或適當自然實驗，但各有假設。BankBench只用固定事件展示會計效果，沒有反事實識別，因此不能用其24案聲稱某政策實際降低擠兌多少。

## 使用邊界與檢查

跨課可讀因果推論與時間序列。本課先要求區分恆等式、條件模型、觀測相關與已識別效果；不知道原因時直接列不確定性，避免把合成圖當實證。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/57.svg" target="_blank" rel="noopener"><img src="assets/figures/57.svg" alt="政策、共同衝擊與結果；BankBench是會計機制展示，沒有估真實政策因果。" loading="lazy"></a><figcaption>BankBench是會計機制展示，沒有估真實政策因果。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「政策、共同衝擊與結果」：指出為何看到兩者同變不能直接歸因。 再回答本單元問題：模型顯示借款能補現金，是否證明真實政策一定阻止擠兌？</p></div>

**練習：**模型顯示借款能補現金，是否證明真實政策一定阻止擠兌？

<details><summary>展開解析</summary>

不證明。模型條件效果與真實行為、資格、信心和反事實不同，需要額外資料與研究設計。

</details>

## 來源與適用範圍

[ECB：Transmission Mechanism of Monetary Policy](https://www.ecb.europa.eu/mopo/intro/transmission/html/index.en.html)。正式傳導機制資料；政策到物價有長短不一且不確定的時滯，不用單一相關證明因果。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
