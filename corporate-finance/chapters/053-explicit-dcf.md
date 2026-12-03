# 企業DCF：逐期現金與折現

先標估值日，再排未來年度。

## 期末現金流

若FCFF在各年末支付、同一風險及目標資本結構下以固定 $w$折現，預測期 $n$年末終值為 $TV_n$：

$$EV_0=\sum_{t=1}^{n}\frac{FCFF_t}{(1+w)^t}+\frac{TV_n}{(1+w)^n}.$$

一筆一年後FCFF110、無其他現金和終值，WACC10%，現值100。FCFF屬所有營運資金提供者，不能用股權成本隨意替代WACC。
## 別把期初付款延後

當期立即投資是估值日現金，無需折現一年。已進入FCFF的支出不可再次外扣；估值日前已付的沉沒成本也不應重複當作未來支出。截止日和預測基準須與財報範圍一致。
## 年中近似

營運現金平均分布全年時，可對明確預測期採年中折現近似，但年末終值仍在年末，除非重新定義。不能把所有現金連同終值任意提前半年度。不同付款規則應分開顯示，模型比較先核對時點。
## 檢查而非只看結果

先展示各期現金、折現因子和現值，再加總。負FCFF可能來自成長投資或營運困難，不能一律刪除。本課例子使用同幣別名目輸入，沒有自動建立跨幣別風險曲線，報告需保留估值日和必要報酬依據。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/40.svg" target="_blank" rel="noopener" aria-label="放大五年DCF：現金與終值的不同時點"><img src="assets/figures/40.svg" alt="五年DCF：現金與終值的不同時點。年中近似只改明確期現金，終值時點須另有定義。" loading="lazy"></a><figcaption>年中近似只改明確期現金，終值時點須另有定義。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「五年DCF：現金與終值的不同時點」：指出把終值提前半年的錯誤。再回答本單元問題：一年後FCFF110，WACC10%，沒有終值，EV多少？</p></div>

**練習：**一年後FCFF110，WACC10%，沒有終值，EV多少？

<details><summary>展開解析</summary>

100；若立即收付，時點不同就不能用同一折現指數。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py dcf`。只驗算明示假設，不連企業帳務、不把虛構預測當正式估值報告。

## 來源與使用邊界

[NYU Damodaran：Valuation](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/val.html)。企業FCFF與股權FCFE不可混用必要報酬。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
