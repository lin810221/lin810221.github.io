# SOFR與隔夜複利

隔夜指標、期限率與事後複利不是同一東西。

## SOFR定位

SOFR是紐約聯準銀行公布的美元國債擔保隔夜資金成本指標。它不是央行所有政策利率、不是所有企業無擔保融資成本，也不是今天就知道未來整季實際利率。幣別、擔保與用途必須先確認。
## 按日數複利

觀察率 $r_i$適用 $d_i>0$日，基礎 $B$、總日數 $d=\sum_i d_i$，簡化複利因子及年化率：

$$A=\prod_i\left(1+r_i\frac{d_i}B\right),\qquad R=(A-1)\frac Bd.$$

3%用一天、3.2%用三天、360基礎，年化約3.1502%。週末權重不是多取三個獨立觀察，算術平均亦不是同一結果。
## 契約調整

回看、觀察位移、付款延後、截斷及假日處理，會改變觀察與計息。官方指數可用於特定相容期間比值，仍需遵照正式方法及資料版本，不能用最新一筆率替代整段複利。
## 已實作的範圍

計算器驗算明示觀察及日權重，不生成真實營業日曆或正式指數歷史。沒有下載即時SOFR、預測明日利率或完成契約文件解析。讀者應把利率來源、觀察期、付款日及複利方式分欄，才能知道兩份報價是否真可比較。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/32.svg" target="_blank" rel="noopener" aria-label="放大隔夜率有日權重與複利"><img src="assets/figures/32.svg" alt="隔夜率有日權重與複利。明示日權重乘積；沒有真實假日、回看或指數歷史。" loading="lazy"></a><figcaption>明示日權重乘積；沒有真實假日、回看或指數歷史。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「隔夜率有日權重與複利」：說明週末三天為何不等於三個獨立觀察。再回答本單元問題：3%一天、3.2%三天，360基礎的複利年化率約多少？</p></div>

**練習：**3%一天、3.2%三天，360基礎的複利年化率約多少？

<details><summary>展開解析</summary>

約3.1502%，保留日權重和乘積；不是兩個觀察直接等權平均。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py overnight`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[New York Fed：Reference Rate Methodology](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates)。隔夜複利、指數與正式方法；教材簡例不取代假日、回看與付款延後條款。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
