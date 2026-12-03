# IRR、MIRR與多重解

報酬率摘要不能取代價值、規模與完整現金流。

## IRR的方程

$$0=\sum_{t=0}^{n}\frac{CF_t}{(1+i)^t}.$$

$i>-1$為內部報酬率。負100、60、60的唯一常規解約13.0662%。多次換號可能有多根或無可解讀根，例如負100、230、負132有10%與20%兩根；不能隨意挑較高值宣稱更好。本課程式只對一次換號及可夾根範圍回值。
## MIRR明示再投資與融資率

$$MIRR=\left(\frac{FV_{positive}}{-PV_{negative}}\right)^{1/n}-1.$$

正流量按指定再投資率累積到終點，負流量按指定融資率折現，兩者金額須正且$n\ge1$。負100、60、60、再投資5%，正終值123，MIRR約10.9054%。這些率是額外假設，不是用改名消除不確定性。
## 排序可能衝突

小規模高IRR不一定比大規模較低IRR創造更多NPV，期間與流量時點也可能造成排序不同。互斥方案通常應回到同機會成本下的增量價值，而非只挑百分比最高。
## 數值解的界線

計算器拒絕不符合單換號條件的例子，並保留未定義，不顯示假精確答案。完整IRR根搜尋、日期型XIRR及非常規投融資不在此簡化工具範圍；原稿會用算例解釋為何需要更完整判斷。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/11.svg" target="_blank" rel="noopener" aria-label="放大IRR可能不是單一答案"><img src="assets/figures/11.svg" alt="IRR可能不是單一答案。符號變動兩次，可有10%與20%兩個IRR；本課單根工具拒絕此類輸入。" loading="lazy"></a><figcaption>符號變動兩次，可有10%與20%兩個IRR；本課單根工具拒絕此類輸入。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「IRR可能不是單一答案」：辨識曲線穿越零的兩個位置。再回答本單元問題：負100、230、負132可以只挑20%說IRR最好嗎？</p></div>

**練習：**負100、230、負132可以只挑20%說IRR最好嗎？

<details><summary>展開解析</summary>

不能；有10%與20%兩根，單一百分比失去一般排序意義，需回到NPV及現金流。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py mirr`。只驗算明示假設，不連企業帳務、不把虛構預測當正式估值報告。

## 來源與使用邊界

[OpenStax：Capital Budgeting](https://openstax.org/books/principles-finance-2e/pages/16-5-choosing-between-projects)。NPV、互斥方案及預算限制；本課另給原創可重算例子。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
