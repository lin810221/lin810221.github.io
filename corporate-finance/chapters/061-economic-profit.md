# 經濟利益：報酬超過資金成本多少

會計利潤先扣除資本機會成本。

## 單期經濟利益

以期初營運投入資本 $IC_{t-1}$、當期NOPAT及相容成本 $w$定義：

$$EP_t=NOPAT_t-wIC_{t-1}.$$

NOPAT120、期初投入1000、成本9%，經濟利益30。這不是現金流，不能直接用EP當FCFF；它是對使用資本後剩餘績效的衡量。
## 和DCF的關係

若 $FCFF_t=NOPAT_t-(IC_t-IC_{t-1})$、固定同一折現率、時點相容，有限預測期的恆等式為：

$$EV_0=IC_0+\sum_{t=1}^{n}\frac{EP_t}{(1+w)^t}+\frac{TV_n-IC_n}{(1+w)^n}.$$

一年期初資本100、NOPAT15、期末資本110、成本10%、終值120，FCFF5，DCF的$125/1.1$約113.6364；EP法的$100+5/1.1+10/1.1$同值。
## 資本定義一致

研發費用化、租賃、商譽及一次性損失會影響資本與NOPAT，調整需兩邊一致。不能挑低資本分母製造高ROIC，再把未計入的投資從FCFF中刪除。當資本非正，普通百分比直觀可能不適用。
## 驗證的意義

ValuationBench逐案核對上述DCF與EP的代數一致，並保留預測期末資本的終值調整。它證明同一假設下兩種分解對得上，不證明輸入風險、利潤或市場需求已被事實確認。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/46.svg" target="_blank" rel="noopener" aria-label="放大ROIC超過成本才有經濟利益"><img src="assets/figures/46.svg" alt="ROIC超過成本才有經濟利益。期初資本口徑：分別負20與正30；EP不是當期自由現金流。" loading="lazy"></a><figcaption>期初資本口徑：分別負20與正30；EP不是當期自由現金流。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「ROIC超過成本才有經濟利益」：找出ROIC7%與12%的結果。再回答本單元問題：NOPAT120、期初投入1000、成本9%，經濟利益？</p></div>

**練習：**NOPAT120、期初投入1000、成本9%，經濟利益？

<details><summary>展開解析</summary>

30；需與FCFF區分，EP不是當期可分配現金。

</details>

## 來源與使用邊界

[NYU Damodaran：Valuation](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/val.html)。企業FCFF與股權FCFE不可混用必要報酬。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
