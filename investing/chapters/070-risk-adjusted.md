# Sharpe、追蹤誤差與資訊比率

分母與年化條件，決定比率能否解釋。

## 樣本Sharpe

$$S_a=\frac{\overline{R_p-r_f}}{s(R_p-r_f)}\sqrt m.$$

$T\ge2$、$m$為一年期數，分母正；本課計算器用固定每期$r_f$。平均月超額1%、月波動5%，在IID近似下年化約0.6928。無風險率若隨時間變動，需逐期對齊；零波動不回傳無限優秀。
## 主動風險與資訊比率

$$TE_a=s(a_t)\sqrt m,\qquad IR_a=\frac{\bar a}{s(a_t)}\sqrt m.$$

$a_t=R_{p,t}-R_{b,t}$同口徑，$s(a_t)>0$才定義IR。月平均主動0.2%、主動標準差1%，年化IR同為約0.6928；兩組合每月完全一樣時TE零、IR未定義，而不是保證好壞。
## 年化與分配限制

自我相關、非穩定波動、厚尾及選擇權式報酬，可能讓單一比率掩蓋風險。負超額報酬時也不能簡單按較不負的比率宣稱更適合全部投資人。短樣本或大量挑選後的最高Sharpe，尤其需要樣本外證據。
## 比率不是生活目標

高比率仍可能在付款時遇到大損失，亦可能來自估價平滑或漏成本。連同總報酬、回撤、流量與未滿足需求報告，不只交一個排行。計算器驗算定義，沒有提供正式績效認證或經理能力檢定。

## 圖解與實作任務

<figure class="iv-figure"><a href="assets/figures/53.svg" target="_blank" rel="noopener" aria-label="放大績效比率的分母"><img src="assets/figures/53.svg" alt="表格：績效比率的分母。Sharpe、超額報酬標準差、未定義；資訊比率、主動報酬標準差、未定義；Sortino本課慣例、全期下檔平方平均根、未定義" loading="lazy"></a><figcaption>年化需額外假設；單一比率不包含全部生活與支付風險。</figcaption></figure>

<div class="iv-task"><strong>讀圖任務</strong><p>讀「績效比率的分母」：逐列辨識假設、定義與限制，說明哪些數字不能直接互換。再回答本單元問題：追蹤誤差零時，資訊比率可以直接叫無限好嗎？</p></div>

**練習：**追蹤誤差零時，資訊比率可以直接叫無限好嗎？

<details><summary>展開解析</summary>

不可以，分母零時未定義；還需看是否固定落後、基準及資料口徑。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py sharpe`。只驗算明示假設，不連帳戶、不下單、不把合成資料當成歷史市場。

## 來源與使用邊界

[MIT OCW：Portfolio Theory](https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/pages/video-lectures-and-slides/portfolio-theory/)。經典理論參考，非2026新發現；課文、圖與算例為原創。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定商品推薦或正式稅務計算。閱讀實際產品仍須核對當期公開說明書、交易限制與自身資金責任。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
