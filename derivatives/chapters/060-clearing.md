# 集中結算、擔保與風險轉移

中央交易對手改變風險結構，並未消除所有風險。

## 先理解這個問題

集中結算讓合格交易經中央交易對手承接並管理淨額、保證金與違約程序。它可降低部分雙邊信用鏈複雜性，但參與者仍需應付現金追繳、結算會員、操作與集中風險。把「有清算」直接等同「無風險」會漏掉壓力時最重要的資金需求。

## 定義、單位與條件

$$
\mathrm{Required\ funding}=\mathrm{IM}+\mathrm{VM}_{\mathrm{due}}+\mathrm{fees}-\mathrm{usable\ collateral}
$$

各項必須是同時點與可使用口徑；IM為初始要求，VM為到期變動付款。式子是資金盤點，不是任何CCP正式保證金算法，合格抵押與折減須依具體規則。

## 手算與情境判讀

假設初始要求10、今天變動付款8、費用1、可用合格現金12，仍需7資金。名目很大的抵押品若不能及時交付或不合格，也不能用帳面價直接填7。

## 使用邊界與檢查

正式清算包含會員關係、客戶資產處理、違約瀑布與極端情境規則，需查實際文件。本課只做制度與現金概念，不宣稱模擬某清算所違約基金或正式IM模型。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/45.svg" target="_blank" rel="noopener"><img src="assets/figures/45.svg" alt="簡化CVA與集中結算的邊界；不含錯向、資金與其他XVA；集中結算仍有追繳和操作風險。" loading="lazy"></a><figcaption>不含錯向、資金與其他XVA；集中結算仍有追繳和操作風險。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「簡化CVA與集中結算的邊界」：指出獨立假設和缺漏的聯動。 再回答本單元問題：集中結算後為何還需要資金壓力測試？</p></div>

**練習：**集中結算後為何還需要資金壓力測試？

<details><summary>展開解析</summary>

追繳可能在市場最緊張時快速增加，且合格抵押與時點有限；信用風險管理改善不等於現金需求消失。

</details>

## 來源與適用範圍

[CME：Margin, Know What Is Needed](https://www.cmegroup.com/education/courses/introduction-to-futures/margin-know-what-is-needed)。官方交易教育核對初始、維持與補款概念；教材保證金全為假設，實際規則、時點及券商加收另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
