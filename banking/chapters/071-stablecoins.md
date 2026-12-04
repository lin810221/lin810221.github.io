# 穩定幣、儲備與贖回承諾

價格錨定目標不等於任何時點都能無條件兌回。

## 先理解這個問題

穩定幣嘗試把價值連到參考資產，但儲備、治理、持有人請求權與贖回管道各異。儲備價值、流動性、保管與法律隔離都會影響壓力時能否兌付。不能只看每枚目標1元，就把它當成合格銀行存款或央行貨幣。

## 定義、單位與條件

$$
\mathrm{Reserve\ coverage}=\frac{V_{\mathrm{eligible\ reserve}}}{\mathrm{Redeemable\ claims}}
$$

分母須正，分子需相容幣別、時點、可動用性及估值。覆蓋率是摘要，不自動包含法律順位、操作、價格衝擊或立即贖回能力；宣稱儲備充足仍需可信證據。

## 手算與情境判讀

承諾可贖回100、儲備帳面102，若其中資產急售折損8，可用值只94。帳面覆蓋超過100%不保證壓力仍全額即時贖回；若有不同級別權利，還需另讀文件。

## 使用邊界與檢查

FSB正式建議重視儲備、透明、贖回與治理，但國際建議不是所有地區已施行的同一法律。教材不推薦任何代幣，也不把區塊鏈透明度等同審計或存保。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/54.svg" target="_blank" rel="noopener"><img src="assets/figures/54.svg" alt="穩定幣帳面儲備不等於即時可贖回；原創折損8，法律權利、保管和可用性另查，不是代幣投資建議。" loading="lazy"></a><figcaption>原創折損8，法律權利、保管和可用性另查，不是代幣投資建議。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「穩定幣帳面儲備不等於即時可贖回」：比較承諾100和壓力可用94。 再回答本單元問題：儲備帳面102、可贖回100，為何仍可能有缺口？</p></div>

**練習：**儲備帳面102、可贖回100，為何仍可能有缺口？

<details><summary>展開解析</summary>

市場價、流動性、可動用性與法律權利可能不同；急售或凍結後可用價值可能低於100。

</details>

## 來源與適用範圍

[FSB：Global Stablecoin Recommendations](https://www.fsb.org/2023/07/high-level-recommendations-for-the-regulation-supervision-and-oversight-of-global-stablecoin-arrangements-final-report/)。2023正式建議供儲備、贖回、治理與監督機制核對；國際建議不等於各地現行法律，也不代表所有穩定幣受到同一保障。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
