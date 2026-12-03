# EV倍數：營運指標要配營運價值

EBITDA不是自由現金流。

## 倍數與企業價值

若可比倍數 $M$適用，目標營運指標為 $X$，簡化企業估值：

$$EV=MX.$$

EBITDA100、可比企業價值對EBITDA倍數為8倍，得到EV800；這還不是股權每股值。若企業價值對營收倍數為2倍、營收1000，EV2000，也須解釋利潤率和成長差異。
## 配對對象

EV對應EBIT、EBITDA或營收等營運量，股權價格則對應扣融資後的股東指標。拿企業價值除淨利混合兩種請求權。租賃若算入債務，分母費用也需相容，不能用調整後EV配未調整營業數字。
## EBITDA的限制

EBITDA尚未扣稅、資本支出及營運資金，設備密集企業即使EBITDA高，也可能少有可分配現金。用相同倍數比較不同設備壽命或維持支出的企業，需解釋經濟差異，不能把折舊加回就視為成本消失。
## 從EV到普通股

使用與DCF相同的權利橋接，再配適用股數。分母為零或負時，普通正倍數的直觀往往失效；虧損企業可研究營收倍數，但必須連結可達成的利潤、再投資與風險，而不是單憑成長故事套高倍數。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/44.svg" target="_blank" rel="noopener" aria-label="放大企業價值對EBITDA倍數倍數與橋接"><img src="assets/figures/44.svg" alt="企業價值對EBITDA倍數倍數與橋接。同假設EBITDA100；EBITDA尚未扣維持投資、稅及營運資金。" loading="lazy"></a><figcaption>同假設EBITDA100；EBITDA尚未扣維持投資、稅及營運資金。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「企業價值對EBITDA倍數倍數與橋接」：每個EV減淨債200後，普通股值各多少？再回答本單元問題：EBITDA100、企業價值對EBITDA倍數8倍，是否表示普通股值800？</p></div>

**練習：**EBITDA100、企業價值對EBITDA倍數8倍，是否表示普通股值800？

<details><summary>展開解析</summary>

EV800，尚需加入適用非營運資產並扣債務及其他請求權。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py multiples`。只驗算明示假設，不連企業帳務、不把虛構預測當正式估值報告。

## 來源與使用邊界

[NYU Damodaran：Valuation Framework](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/background/valintro.htm)。現金流、折現率及價值範圍配對；不照抄原案例。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
