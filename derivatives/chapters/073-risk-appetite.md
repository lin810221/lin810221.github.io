# 風險胃納、承受能力與責任

風險願意承擔多少，需受實際資金能力限制。

## 先理解這個問題

風險胃納是組織為達目標願意承擔的風險，承受能力則受資本、流動性、法律與營運限制。高階治理要讓兩者連到可執行限額與責任，不能用一句「可以承受波動」跳過壓力時誰支付現金。

## 定義、單位與條件

$$
\mathrm{Buffer}_{s}=C_{\mathrm{confirmed}}-O_s,\quad \min_s\mathrm{Buffer}_s\ge B_{\mathrm{policy}}
$$

$C$ 是壓力時仍確認可用的資金，$O_s$ 是情境 $s$ 的即時需求，$B_{\mathrm{policy}}$ 是組織自行核准的最低緩衝。這是政策約束示意，不是適用所有人的安全門檻。

## 手算與情境判讀

確認資金30，三情境需10、25、40，最差緩衝負10。即使平均需求只有25，仍有情境無法支付；需要減少需求、增加已確認資金或接受明確的例外風險。

## 使用邊界與檢查

政策要指出決策人、資料更新與超限升級。不得把尚在談判授信算成確認資金，也不應選擇性刪掉最難的情境來讓指標過關；課程模板供練習推理，不指定個人槓桿。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/55.svg" target="_blank" rel="noopener"><img src="assets/figures/55.svg" alt="資金能力要通過每個指定壓力；平均需求可低於30，但最差情境仍缺10；不自動新增授信。" loading="lazy"></a><figcaption>平均需求可低於30，但最差情境仍缺10；不自動新增授信。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「資金能力要通過每個指定壓力」：比較平均需求與最差缺口。 再回答本單元問題：平均需求低於可用現金，為何還會不合政策？</p></div>

**練習：**平均需求低於可用現金，為何還會不合政策？

<details><summary>展開解析</summary>

政策可能要求所有指定壓力情境都保有緩衝；平均值掩蓋最差時點或情境的支付缺口。

</details>

## 來源與適用範圍

[BIS：Basel Framework, Market Risk](https://www.bis.org/committees/bcbs/basel-framework/standard/mar)。2026-12-04核對官方框架入口；監理ES包含流動性期間、壓力校準與核准條件，簡化教學ES不能宣稱監理合規，各地實施時間另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
