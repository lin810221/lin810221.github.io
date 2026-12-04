# Monte Carlo、反向配對與標準誤

抽樣近似的誤差要和模型誤差分開。

## 先理解這個問題

模擬先按指定風險中性模型生成終價，計算每條路徑的到期付款，再折現平均。反向配對使用同一常態亂數的正負值降低部分變異，但同一對兩個樣本互相關聯，不能當成兩個獨立觀察去低估標準誤。固定種子則讓教材能重現。

## 定義、單位與條件

$$
S_T=S_0e^{(r-q-\sigma^2/2)T+\sigma\sqrt T Z},\quad Y_j=\tfrac12e^{-rT}[g(S_T(Z_j))+g(S_T(-Z_j))]\\ \widehat V=\overline Y,\qquad \operatorname{SE}(\widehat V)=s_Y/\sqrt M
$$

$Z_j$ 為獨立標準常態，$M\ge2$ 是獨立配對數。約95%區間用 $\widehat V\pm1.96\operatorname{SE}$，只是大樣本近似，不是價格或收益的保證範圍。

## 手算與情境判讀

基準輸入、種子7、4000對，實測價約9.45364、標準誤0.11783，可與解析價9.41340交叉核對。這是一次可重跑結果，不代表每次模擬都必然落在同一倍數誤差內。

## 使用邊界與檢查

本實作只處理歐式終點付款，未處理美式最適停止或障礙穿越；抽樣誤差小也不代表模型假設正確。把配對均值當獨立樣本，是本單元測試的重要檢查。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/36.svg" target="_blank" rel="noopener"><img src="assets/figures/36.svg" alt="反向配對模擬與獨立誤差單位；正負亂數同對相關；近似區間僅反映抽樣誤差，不反映模型錯誤。" loading="lazy"></a><figcaption>正負亂數同對相關；近似區間僅反映抽樣誤差，不反映模型錯誤。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「反向配對模擬與獨立誤差單位」：辨識4000對和8000獨立樣本的差別。 再回答本單元問題：4000對反向樣本應用4000還是8000算獨立樣本標準誤？</p></div>

**練習：**4000對反向樣本應用4000還是8000算獨立樣本標準誤？

<details><summary>展開解析</summary>

使用4000個配對均值及其樣本標準差；同一對內正負樣本相關，不能直接當8000獨立值。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py monte-carlo`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[MIT OpenCourseWare：Black–Scholes Formula and Risk Neutral Valuation](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/resources/18642-lecture-21-version-2_mp4/)。2024課程的正式公開教材；本課文字、算例、程式與圖解原創，理論假設不等於市場實況。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
