# FCFE與FCFF：等價需要相容假設

現金流對象不同，不能只換一個折現率。

## 股權現金的折現

若 $FCFE_t$屬普通股、股權必要率 $k_e$與融資政策相容，則：

$$E_0=\sum_{t=1}^{n}\frac{FCFE_t}{(1+k_e)^t}+\frac{TV^{E}_n}{(1+k_e)^n}.$$

一年後股權現金110、必要率10%、無其他現金與終值，股權現值100。企業FCFF則需先估EV，再橋接不同請求權。
## 現金流的對應

在稅盾可按利息即時完整利用的特例：

$$FCFE=FCFF-I(1-\tau)+\Delta D.$$

FCFF100、利息20、稅20%、新增淨借款10，FCFE94。若實際稅盾不同，要用實際營運稅與實際所得稅的差額，不能硬套固定稅率。
## 等價不是任意輸入都成立

債務政策、折現率、終值、非營運資產和稅務假設相容時，兩路估值可一致。變動槓桿通常也改變股權必要率，不能從任意債務預測挑一條FCFE，再用固定Ke就要求等於固定WACC的企業估值。
## 本課驗證的界線

案例逐年驗證FCFE和FCFF的現金恆等式，並驗證DCF與經濟利益的代數一致。沒有宣稱任意變動槓桿下固定股權成本DCF也相等。這能區分「現金勾稽正確」與「所有估值率和政策已完整校準」。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/42.svg" target="_blank" rel="noopener" aria-label="放大EV與普通股現金流的範圍"><img src="assets/figures/42.svg" alt="EV與普通股現金流的範圍。負橋接保留請求權缺口，不把負數當普通股有限責任市場報價。" loading="lazy"></a><figcaption>負橋接保留請求權缺口，不把負數當普通股有限責任市場報價。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「EV與普通股現金流的範圍」：說明FCFE配Ke要另核對融資政策。再回答本單元問題：FCFF100、利息20、即時可用稅20%、淨借款10，FCFE？</p></div>

**練習：**FCFF100、利息20、即時可用稅20%、淨借款10，FCFE？

<details><summary>展開解析</summary>

94；稅盾不可即時完整利用時需改用實際稅盾。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py fcfe`。只驗算明示假設，不連企業帳務、不把虛構預測當正式估值報告。

## 來源與使用邊界

[NYU Damodaran：Valuation](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/val.html)。企業FCFF與股權FCFE不可混用必要報酬。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
