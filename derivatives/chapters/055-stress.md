# 聯合壓力與反向壓力測試

嚴重而有機制的故事，比任意放大單一數字更有用。

## 先理解這個問題

壓力測試先指定一個經濟機制，再同時改變相關價格、波動、流動性與資金條件。它可以不附機率，但必須清楚標明是情境。反向壓力則從不可接受結果出發，尋找哪些組合會造成破口，而不是只挑一個看起來大的價格變動。

## 定義、單位與條件

$$
\Delta V_{\mathrm{full}}=V(S+\delta S,\sigma+\delta\sigma,r+\delta r,T-\delta t)-V(S,\sigma,r,T)
$$

輸入必須仍在模型有效範圍，$T-\delta t\ge0$。這裡先固定其他契約條款；完整市場與資金壓力還應另外處理買賣價差、信用、追繳與可成交數量。

## 手算與情境判讀

基準買權遇現價跌20、波動升20個百分點，應完整重估後再判斷多空損失；方向與波動可能部分相抵。若只套Delta乘負20，會漏掉Vega與曲率，也看不到模型誤差。

## 使用邊界與檢查

課程15組價格與波動變動表保留完整重估與近似差，未模擬價格衝擊或實際機率。壓力結果需連到可動用資金與行動責任，不能只是一張沒有決策的熱圖。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/42.svg" target="_blank" rel="noopener"><img src="assets/figures/42.svg" alt="價格與波動聯合壓力的完整重估；同時波動20%→30%，無時間推進；不含交叉與更高階的近似有殘差。" loading="lazy"></a><figcaption>同時波動20%→30%，無時間推進；不含交叉與更高階的近似有殘差。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「價格與波動聯合壓力的完整重估」：比較完整估價與局部Taylor近似。 再回答本單元問題：壓力情境是否一定要有機率？</p></div>

**練習：**壓力情境是否一定要有機率？

<details><summary>展開解析</summary>

不一定。可以是機制清楚的假設情境，但不能因此把結果稱為某信心水準的VaR或未來發生機率。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py stress`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[BIS：Basel Framework, Market Risk](https://www.bis.org/committees/bcbs/basel-framework/standard/mar)。2026-12-04核對官方框架入口；監理ES包含流動性期間、壓力校準與核准條件，簡化教學ES不能宣稱監理合規，各地實施時間另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
