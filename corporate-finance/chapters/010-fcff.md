# 企業自由現金流與再投資

營運產生的利益，還需扣掉維持及成長資金。

## FCFF的明示定義

$$FCFF=NOPAT+D\!A-CapEx-\Delta NWC.$$

$D\!A\ge0$為已在營運利益扣除的非現金折舊攤銷，$CapEx\ge0$為資本支出，$\Delta NWC$為非現金營運資金期末減期初。EBIT100、營運稅20、折舊20、投資40、營運資金增加10，FCFF50。
## 不是法定現金流量表一欄

財報營業現金可能包含利息、稅、其他分類及範圍效果，不能直接叫FCFF。借款、增資或還本金不是未融資營運自由現金流；本式要在一致的營運與稅口徑下重建，並保留主表到估值的橋接。
## 正負值的意義

負FCFF可能來自高成長投資，也可能營運惡化；正值也可能因暫時砍設備支出。先看資金用途與未來回報，不能單看符號判好壞。成長若需要資產，必須反映於再投資，不得只提高營收。
## 邊界與時間

本式假設所需項目已完整分類，沒有漏掉租賃、研發正常化或併購等影響。後續計算器用簡化現金稅，真實企業仍需逐項調整。估值採FCFF時搭配一致企業資金成本，不能用股東必要報酬混折。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/08.svg" target="_blank" rel="noopener" aria-label="放大FCFF到FCFE：融資與實際稅盾"><img src="assets/figures/08.svg" alt="FCFF到FCFE：融資與實際稅盾。圖中稅盾4是條件假設；虧損時不能自動取利息的20%。" loading="lazy"></a><figcaption>圖中稅盾4是條件假設；虧損時不能自動取利息的20%。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「FCFF到FCFE：融資與實際稅盾」：將完整即時稅盾4改為2，重算股權現金。再回答本單元問題：EBIT100、稅20、折舊20、投資40、營運資金增加10，FCFF？</p></div>

**練習：**EBIT100、稅20、折舊20、投資40、營運資金增加10，FCFF？

<details><summary>展開解析</summary>

50；新增借款不屬此未融資營運現金流。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py fcff`。只驗算明示假設，不連企業帳務、不把虛構預測當正式估值報告。

## 來源與使用邊界

[NYU Damodaran：Valuation](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/val.html)。企業FCFF與股權FCFE不可混用必要報酬。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
