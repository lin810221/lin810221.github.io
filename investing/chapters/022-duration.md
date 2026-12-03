# 存續期間與凸性

用局部敏感度解釋利率變動，並記得近似的範圍。

## 付款加權時間

$$D_M=\frac{\sum_t t\,CF_t/(1+y)^t}{P},\qquad D_{mod}=\frac{D_M}{1+y}.$$

在正價格、年末非負現金流及$y>-1$下，$D_M$為Macaulay存續期間，$D_{mod}$為修正存續期間。五年零息債的前者為5，若殖利率5%，後者約4.7619。它不是債券到期年限的一律替代值。
## 一階價格近似

$$\frac{\Delta P}{P}\approx-D_{mod}\Delta y.$$

$\Delta y$用小數率變動，例如上升一個百分點輸入0.01。上述零息債近似跌4.7619%；變動大、曲線非平行或有選擇權時，單一duration可能失準，不能拿局部導數當保證。
## 加入凸性

$$C=\frac{\sum_t t(t+1)CF_t/(1+y)^{t+2}}{P},\quad \frac{\Delta P}{P}\approx-D_{mod}\Delta y+\tfrac12C(\Delta y)^2.$$

同一零息例凸性約27.2109，升息一點的二階近似約負4.6259%。這裡固定現金流，未涵蓋可贖回債的負凸性、信用利差或不同期限曲線變動。
## 配置上的使用

把債券部位的利率敏感度與付款責任對照，同時看信用與貨幣。低股市beta不代表債券沒有下跌風險；股債也可能同時因利率或通膨衝擊受損。真正負債配對須另檢查現金流及曲線風險。

## 圖解與實作任務

<figure class="iv-figure"><a href="assets/figures/17.svg" target="_blank" rel="noopener" aria-label="放大duration是局部近似"><img src="assets/figures/17.svg" alt="duration是局部近似。橫軸殖利率變動（小數），縱軸價格／元；數值由圖說的明示假設計算。" loading="lazy"></a><figcaption>基準殖利率5%，固定現金流；越大變動越應檢查凸性與其他風險。</figcaption></figure>

<div class="iv-task"><strong>讀圖任務</strong><p>讀「duration是局部近似」：讀出座標、方向與變化，說明這是條件模型而非未來預測。再回答本單元問題：殖利率上升1個百分點，修正存續期間4.76的一階變化約多少？</p></div>

**練習：**殖利率上升1個百分點，修正存續期間4.76的一階變化約多少？

<details><summary>展開解析</summary>

約負4.76%，率變動用0.01；這是局部近似，不涵蓋信用、選擇權或曲線非平行風險。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py bond`。只驗算明示假設，不連帳戶、不下單、不把合成資料當成歷史市場。

## 來源與使用邊界

[FINRA：Duration and Interest Rate Risk](https://syndication.finra.org/content/duration-what-interest-rate-hike-could-do-your-bond-portfolio)。存續期間是局部利率敏感度；不能替代全部債券風險。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定商品推薦或正式稅務計算。閱讀實際產品仍須核對當期公開說明書、交易限制與自身資金責任。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
