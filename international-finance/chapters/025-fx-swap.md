# 換匯交易：近端與遠端兩腿

短期取得外幣的同時，承諾未來換回。

## 先理解這個問題

FX swap通常把近端換匯和反向遠端換匯包在一起。它可協助銀行或企業調整幣別資金，而不是單純押一個即期方向。近端取得外幣不等於永久增加淨財富，遠端仍有返還外幣的義務及滾動風險。

## 定義、單位與條件

$$
D_{\mathrm{near}}=-HS,\quad F_{\mathrm{near}}=H;\qquad D_{\mathrm{far}}=HK,\quad F_{\mathrm{far}}=-H
$$

本例是近端買外幣、遠端賣回，$H>0$ 是相同外幣本金，$S,K>0$ 為本幣／外幣；正號收、負號付。先忽略兩端價差、額外費用及不同本金設計。各幣別的近遠端需各自做資金表。

## 手算與情境判讀

近端按 $30$ 買 $100$ 外幣，付 $3000$ 本幣；遠端按 $30.6$ 賣回，收 $3060$ 本幣並付 $100$ 外幣。不能只看到多收 $60$ 本幣便說賺到利息，因為近端本幣資金與外幣用途均有成本。

## 使用邊界與檢查

FX swap不等於長期交叉貨幣利率交換。實際近端可為即期或其他日期，名目本金、交易方向和遠端點數需逐一讀取；到期再借不到外幣時仍有資金壓力。

## 圖解與讀圖任務

<figure class="fx-figure"><a href="assets/figures/19.svg" target="_blank" rel="noopener"><img src="assets/figures/19.svg" alt="FX swap先拿資金，後面仍要還；收為正、付為負；不是多收60就無條件賺60，資金用途與成本需核對。" loading="lazy"></a><figcaption>收為正、付為負；不是多收60就無條件賺60，資金用途與成本需核對。</figcaption></figure>

<div class="fx-task"><strong>讀圖任務</strong><p>讀圖「FX swap先拿資金，後面仍要還」：逐腿列出誰取得何種貨幣。 再回答本單元問題：近端取得美元後，能把遠端美元付款義務忽略嗎？</p></div>

**練習：**近端取得美元後，能把遠端美元付款義務忽略嗎？

<details><summary>展開解析</summary>

不能。近端只是取得某段期間的美元使用，遠端承諾仍在，若資金用途未在到期回收就可能需要再融資。

</details>

## 來源與適用範圍

[BIS：Basic mechanics of FX swaps and cross-currency basis swaps](https://www.bis.org/publications/basic-mechanics-fx-swaps-and-cross-currency-basis-swaps)。2008機制說明，非新版契約規範；浮動基準、日數、折現、抵押與基差符號須依實際條款。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
