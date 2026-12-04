# 信用風險、備抵與核銷

借款人不還錢，存款義務不會自動取消。

## 先理解這個問題

信用風險包含違約、回收、遷徙及集中。真實會計可能先以備抵反映預期損失，日後核銷未必再減相同權益；若沒有先提備抵，則損失會侵蝕收益或權益。本課明示採直接未備抵核銷示範，避免把真實制度全部簡化成同一筆。

## 定義、單位與條件

$$
\mathrm{EL}=\mathrm{PD}\times\mathrm{LGD}\times\mathrm{EAD};\qquad \Delta\mathrm{Loans}=-\ell,\ \Delta E=-\ell
$$

EL簡式需相容期間與定義，$0\le\mathrm{PD},\mathrm{LGD}\le1$，$\mathrm{EAD}\ge0$；多因素相關與分期需另處理。後兩項適用本課未先備抵的直接核銷，存款與準備金不變。

## 手算與情境判讀

曝險100、PD2%、LGD60%，簡化期望損失1.2，不是每次必損1.2。若A直接核銷放款100，權益80變負20，存款580仍是銀行義務，不能扣掉100存款假裝帳平。

## 使用邊界與檢查

EL、會計預期信用損失與監理資本不同，不能用簡單乘積取代正式模型。案例不重現IFRS9備抵或真實違約分布，也不以合成壓力估實際銀行損失機率。

## 圖解與讀圖任務

<figure class="bk-figure"><a href="assets/figures/21.svg" target="_blank" rel="noopener"><img src="assets/figures/21.svg" alt="信用損失與集中：兩種風險訊息；未備抵直接核銷不是完整IFRS9；集中度不包含組間相關。" loading="lazy"></a><figcaption>未備抵直接核銷不是完整IFRS9；集中度不包含組間相關。</figcaption></figure>

<div class="bk-task"><strong>讀圖任務</strong><p>讀圖「信用損失與集中：兩種風險訊息」：分清損失額、期望損失與集中度。 再回答本單元問題：核銷100為何不等於消滅100公眾存款？</p></div>

**練習：**核銷100為何不等於消滅100公眾存款？

<details><summary>展開解析</summary>

因借款資產受損不會自動解除銀行對存款人的義務；本課直接核銷減放款和權益。

</details>

## 選讀：離線重算

在下載包的 `examples` 執行 `python run_examples.py writeoff`。先完成手算再核對輸出，核心閱讀不需程式。這是原創假設模型，不連線、不下單，無實際行情或交易授權。

## 來源與適用範圍

[BIS：Basel Framework, Risk-based Capital](https://www.bis.org/committees/bcbs/basel-framework/standard/rbc)。核對國際資本框架，最低標準、緩衝與個別加成分開。各地法規與生效期另查；案例權益並非CET1、RWA權重全為假設。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
