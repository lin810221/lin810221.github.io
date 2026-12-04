# 交叉貨幣交換與長期融資

本金、兩種利息與到期返還都要列出。

## 先理解這個問題

交叉貨幣交換通常有兩幣本金及多次利息，能將某幣別融資現金流轉成另一幣別。與只有近遠端兩腿的FX swap相比，它多了期間重設、利息交換與基差等條款。資金轉換後仍有信用、擔保、基差與提前解約風險。

## 定義、單位與條件

$$
V_D=\sum_i D_D(t_i)C_{D,i}+S\sum_j D_F(u_j)C_{F,j}
$$

$C_{D,i},C_{F,j}$ 是從持有人視角帶正負號的未來本外幣現金流，含本金；$S>0$ 本幣／外幣，折現因子須與抵押和跨幣曲線一致。此式是現金流估值框架；浮動未來現金流須先依適當遠期曲線投影。

## 手算與情境判讀

若一年後收本幣 $3060$、付外幣 $100$，在兩幣折現因子 $0.97$、$0.99$ 與即期 $30$ 下，價值為 $3060\times0.97-100\times0.99\times30=-1.8$ 本幣。多期交易要把每期利息與本金全列入。

## 使用邊界與檢查

不能把兩個任意無擔保利率曲線貼在一起便宣稱已完成抵押跨幣估值。重設本金型、固定本金型、不同基準與加點位置皆有差異；本課不實作完整市場曲線引擎。

## 圖解與讀圖任務

<figure class="fx-figure"><a href="assets/figures/21.svg" target="_blank" rel="noopener"><img src="assets/figures/21.svg" alt="交叉貨幣交換要有全期現金流；與只有近遠端的FX swap不同；實際估值需抵押與跨幣曲線一致。" loading="lazy"></a><figcaption>與只有近遠端的FX swap不同；實際估值需抵押與跨幣曲線一致。</figcaption></figure>

<div class="fx-task"><strong>讀圖任務</strong><p>讀圖「交叉貨幣交換要有全期現金流」：分開本金、利息與抵押的角色。 再回答本單元問題：只比較交換兩側票息，為何可能低估風險？</p></div>

**練習：**只比較交換兩側票息，為何可能低估風險？

<details><summary>展開解析</summary>

還有本金返還、日期、利率重設、跨幣基差、抵押及提前終止市值；票息相近不代表現金流等價。

</details>

## 來源與適用範圍

[BIS：Basic mechanics of FX swaps and cross-currency basis swaps](https://www.bis.org/publications/basic-mechanics-fx-swaps-and-cross-currency-basis-swaps)。2008機制說明，非新版契約規範；浮動基準、日數、折現、抵押與基差符號須依實際條款。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
