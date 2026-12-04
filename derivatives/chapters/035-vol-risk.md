# 隱含與實現波動、Gamma與Theta

波動交易的結果需要整條價格與調倉路徑。

## 先理解這個問題

買進選擇權並動態避Delta，常被用來說明波動交易。若價格連續、模型條件接近且調倉足夠頻繁，Gamma帶來的價格變動收益和時間成本之差，可連到實現與模型變異差。但真實交易仍受跳躍、波動微笑、利息與成本影響，不能只比較兩個年化數字。

## 定義、單位與條件

$$
d\Pi_{\mathrm{long,hedged}}\approx\tfrac12\Gamma S^2(\sigma_{\mathrm{real}}^2-\sigma_{\mathrm{model}}^2)\,dt
$$

這是指定擴散、連續Delta避險並已適當處理融資的局部示意，$\Gamma$ 為多頭曲率、$dt>0$ 為年。它不是本課離散帳簿的精確會計式，賣方方向相反。

## 手算與情境判讀

若同點Gamma0.02、現價100、模型波動20%、局部實現30%，每年化單位的局部差為5；乘很短的時間才是該段近似。不能將全年Gamma固定後直接宣布可賺5。

## 使用邊界與檢查

本課用逐筆自籌帳簿驗算離散結果，不以這一式替代現金流。觀察到高實現波動仍可能因已付高IV或頻繁交易費而虧損；價格跳躍時二階擴散近似尤其有限。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/27.svg" target="_blank" rel="noopener"><img src="assets/figures/27.svg" alt="低Vega放大反解不確定性；價格誤差0.2除原始Vega，再轉百分點；並非實際市場估計。" loading="lazy"></a><figcaption>價格誤差0.2除原始Vega，再轉百分點；並非實際市場估計。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「低Vega放大反解不確定性」：比較同樣0.2價格誤差的IV影響。 再回答本單元問題：實現波動高於模型波動，買方一定賺嗎？</p></div>

**練習：**實現波動高於模型波動，買方一定賺嗎？

<details><summary>展開解析</summary>

不能保證。這是嚴格條件下的局部近似，實際權利金、路徑、Gamma變化、跳躍、融資與成本都影響結果。

</details>

## 來源與適用範圍

[Options Industry Council：Understanding Options Greeks](https://www.optionseducation.org/advancedconcepts/understanding-options-greeks)。Greeks是條件敏感度；本課另外明列原始導數、百分點與每日單位，避免工具口徑混用。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
