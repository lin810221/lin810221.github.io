# 匯率預測的樣本外檢驗

先決定在當時能知道什麼，再計算誤差。

## 先理解這個問題

把最終修訂數據放回過去預測，或先看全部資料再選模型，會造成看似準確的洩漏。先固定預測起點、可得資訊、期限與基準，再用滾動或擴張窗口重做。隨機漫步等簡單基準值得保留，模型複雜不保證有用。

## 定義、單位與條件

$$
RMSE=\sqrt{\frac1n\sum_{t=1}^{n}(\widehat S_t-S_t)^2}
$$

$n>0$ 是相同預測期與報價方向的樣本外觀測數；$\widehat S_t$ 必須由目標實現前可取得資料產生。RMSE單位與報價相同，對大誤差較敏感；不同幣對的絕對誤差不可不標準化就直接比較。

## 手算與情境判讀

兩次預測誤差為 $1$ 和 $-3$ 本幣／外幣，RMSE為 $\sqrt5\approx2.236068$。平均誤差為 $-1$，不能取其絕對值當RMSE。誤差較小也不保證扣成本後的決策更好。

## 使用邊界與檢查

資料修訂、提前公布、重疊區間、模型調參與多重嘗試都要記錄。預測能力、因果解釋及避險效用分開驗證；沒有實測回測就明說只是情境推算。

## 圖解與讀圖任務

<figure class="fx-figure"><a href="assets/figures/27.svg" target="_blank" rel="noopener"><img src="assets/figures/27.svg" alt="預測驗證先鎖資訊，再看結果；遠期偏誤回歸與可交易獲利不同；重疊預測期要處理誤差相關。" loading="lazy"></a><figcaption>遠期偏誤回歸與可交易獲利不同；重疊預測期要處理誤差相關。</figcaption></figure>

<div class="fx-task"><strong>讀圖任務</strong><p>讀圖「預測驗證先鎖資訊，再看結果」：指出哪個步驟若偷看未來就失效。 再回答本單元問題：可以用全樣本挑最佳模型，再稱剩下資料是樣本外嗎？</p></div>

**練習：**可以用全樣本挑最佳模型，再稱剩下資料是樣本外嗎？

<details><summary>展開解析</summary>

不可以。若選模型時已看過目標區間，就有資訊洩漏；需要獨立保留或嵌套驗證，並固定可得資訊。

</details>

## 來源與適用範圍

[ECB：Euro foreign exchange reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html)。官方參考匯率供資訊用途，並非本課可執行交易報價；單位多為每一歐元的外幣，需先轉向。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
