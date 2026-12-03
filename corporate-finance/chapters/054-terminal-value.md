# 終值：成長、再投資與穩態

永續公式有明確的收斂和營運條件。

## 下一年現金流

設預測期末營收 $S_n$、穩態EBIT率 $m$、稅率 $\tau$、成長率 $g$及新增投入資本報酬 $R$，在本課簡化穩態中：

$$NOPAT_{n+1}=S_n(1+g)m(1-\tau),\quad FCFF_{n+1}=NOPAT_{n+1}\left(1-\frac{g}{R}\right).$$

本課計算器要求 $0\leq g<R$、$0\leq m,\tau\leq1$。營收1000、成長3%、率15%、稅20%、ROIC15%，下一年NOPAT123.6，再投資24.72，FCFF98.88。
## 永續終值

若穩態WACC為 $w>g$，期末價值為：

$$TV_n=\frac{FCFF_{n+1}}{w-g}.$$

上述現金流配WACC9%，終值1648，還需折現回估值日。當 $w\leq g$時級數不收斂，不應顯示無限大或負值來假裝有效估值。
## 穩態不是任意正常化

利潤、成長、風險、資本強度和競爭須能持續；從虧損突然跳到高利潤，需要可信過渡。永續成長不能長期超越相容經濟體，也不能不支付再投資。案例設定終值利潤率，是待評估假設而不是已證明的未來。
## 退出倍數不同假設

終值也可用退出倍數，但需說明同口徑指標與市場條件。不能從永續法和倍數法挑高者就宣稱較準；應比較各自隱含的成長、報酬和估值依賴。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/41.svg" target="_blank" rel="noopener" aria-label="放大終值依賴ROIC與再投資"><img src="assets/figures/41.svg" alt="終值依賴ROIC與再投資。營收1000、穩態率15%、稅20%、WACC9%、ROIC15%；非市場參數。" loading="lazy"></a><figcaption>營收1000、穩態率15%、稅20%、WACC9%、ROIC15%；非市場參數。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「終值依賴ROIC與再投資」：看成長增加時再投資也同步變動。再回答本單元問題：下一年FCFF98.88、WACC9%、成長3%，期末終值？</p></div>

**練習：**下一年FCFF98.88、WACC9%、成長3%，期末終值？

<details><summary>展開解析</summary>

1648；仍須折現回估值日，並驗證穩態和再投資假設。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py terminal`。只驗算明示假設，不連企業帳務、不把虛構預測當正式估值報告。

## 來源與使用邊界

[NYU Damodaran：Terminal Value Questions](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/project/prques.htm)。終值需連結穩態再投資；永續成長與退出倍數是不同假設。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
