# 交易對手曝險與未來替代成本

名目本金、當前市值與信用曝險是三件事。

## 先理解這個問題

交易對手違約時，若契約對我有正價值，需要重新建立部位，可能損失替代成本。當前價值為零也不表示未來曝險為零，價格移動後契約可能變成正值。另一方面，負價值通常是我方義務，不可不加條件把它當成對方欠我的信用資產。

## 定義、單位與條件

$$
E_t=\max(V_t-C_t,0),\quad \operatorname{EPE}_t=\mathbb E[E_t],\quad \operatorname{PFE}_{\alpha,t}=Q_{\alpha}(E_t)
$$

$C_t$ 為相容規則下可用於抵減的淨擔保品，$V_t$ 是指定淨額集合價值。EPE與PFE需明示測度、期間與擔保規則；此簡式未處理關閉期間價格變動與法律成本。

## 手算與情境判讀

契約今日值12、可有效抵減擔保8，簡化曝險4；若價值負3且無擔保，正曝險為0，但我方仍欠3。名目100不能直接當這兩情況的曝險。

## 使用邊界與檢查

實際曝險還取決於重估、追繳、違約後平倉期間及淨額法律效力。本課定義與簡例不替代正式對手限額、PFE模型或監理曝險額。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/43.svg" target="_blank" rel="noopener"><img src="assets/figures/43.svg" alt="市值、擔保與正曝險；擔保8須已確認可有效抵減；未含平倉期間與法律成本。" loading="lazy"></a><figcaption>擔保8須已確認可有效抵減；未含平倉期間與法律成本。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「市值、擔保與正曝險」：比較負市值與正曝險的差別。 再回答本單元問題：新交換初始價值零，為何仍需信用限額？</p></div>

**練習：**新交換初始價值零，為何仍需信用限額？

<details><summary>展開解析</summary>

未來市場變動可讓價值轉正，而違約和平倉期間仍可能造成替代成本；當前零不是整個存續期間都零。

</details>

## 來源與適用範圍

[BIS：Basel Framework, Market Risk](https://www.bis.org/committees/bcbs/basel-framework/standard/mar)。2026-12-04核對官方框架入口；監理ES包含流動性期間、壓力校準與核准條件，簡化教學ES不能宣稱監理合規，各地實施時間另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
