# 營業利益、稅與NOPAT

先分開營運成果與融資影響。

## 從EBIT到稅後營運利益

$$NOPAT=EBIT-T_{op}.$$

$T_{op}$為在明示假設下的營運所得稅，不是所有實付稅。在EBIT100、可完整使用20%稅負的簡例，NOPAT80。若虧損不會立即退款，不能仍機械把負EBIT乘稅率創造當期現金利益。
## 簡化案例的稅政策

$$T_{op}=\max(EBIT,0)\tau.$$

$0\le\tau\le1$為教學假設率，EBIT負100時稅零、NOPAT負100。本課完整案例用20%，不含虧損扣抵、遞延稅、優惠或跨國稅法，不能作正式企業申報。實際稅的時間與可用性需另建模。
## EBITDA與折舊

EBITDA未扣折舊攤銷，EBIT已扣；做自由現金流可加回非現金折舊，但仍需扣資本支出。忽略設備耗用而把EBITDA當可全分配現金，會低估資產密集企業需求。會計與稅法折舊也可能不同。
## 正常化的依據

處分、重組與非營運項目應逐項橋接並保留稅影響，不只剔除壞消息。先固定期間、歸屬、準則及分類，再建立可持續營運假設。數字看起來穩定不代表已證實，還要看企業證據及反例。

## 圖解與實作任務

<figure class="cf-figure"><a href="assets/figures/07.svg" target="_blank" rel="noopener" aria-label="放大NOPAT到FCFF的橋接"><img src="assets/figures/07.svg" alt="NOPAT到FCFF的橋接。原創假設：120加40減70減20等於70；FCFF尚未扣利息。" loading="lazy"></a><figcaption>原創假設：120加40減70減20等於70；FCFF尚未扣利息。</figcaption></figure>

<div class="cf-task"><strong>讀圖任務</strong><p>讀「NOPAT到FCFF的橋接」：核對折舊加回與再投資扣除。再回答本單元問題：虧損EBIT負100，能否直接把20%當當期退稅20？</p></div>

**練習：**虧損EBIT負100，能否直接把20%當當期退稅20？

<details><summary>展開解析</summary>

不能。若無立即退稅假設，本例稅零、NOPAT負100，其他稅務效益需另判斷。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py fcff`。只驗算明示假設，不連企業帳務、不把虛構預測當正式估值報告。

## 來源與使用邊界

[OpenStax：Principles of Finance 2e](https://openstax.org/books/principles-finance-2e/pages/1-1-what-is-finance)。正式第二版基礎資料；課文、圖解及算例為本課原創，美國制度不移植台灣。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定企業估值結論或正式稅務計算。分析實際企業仍須核對估值日、權利、準則與當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
