# 損失、損益與風險期間

先約定正號代表損失，再談尾端。

## 先理解這個問題

風險計算最常見的隱性錯誤，是把正損益當正損失再取錯尾端。應明定部位方向、計價貨幣、風險期間、期間現金與估值口徑。若價格變動與利率利息分開，報告需說明是否是純市場價變，不能讓使用者以為包含全部實際交易損益。

## 定義、單位與條件

$$
\mathrm{PnL}_h=V_{t+h}+\mathrm{CF}_{t,t+h}-V_t,\qquad L_h=-\mathrm{PnL}_h
$$

$V$ 為一致估值口徑，$\mathrm{CF}$ 是移到共同比較日期的期間淨現金，$h>0$ 為明列期間；$L_h<0$ 表收益。長短倉都要依同一記帳方向轉換。

## 手算與情境判讀

今天價值100，明天重估94，期間收現金2，忽略一天利息時損益負4、損失正4。若忘記現金，會錯報損失6；若全部情境賺錢，某些VaR或ES可為負，不應硬截為零。

## 使用邊界與檢查

HedgeBench最終淨現金是已清股與結算後的整體損益；獨立風險面板則用明示損失樣本。不同來源與期間不混用，尤其不能把一年模型分布說成一天風險。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/37.svg" target="_blank" rel="noopener"><img src="assets/figures/37.svg" alt="損益反號才是正損失；初值100、末值94、收2；未計利息的簡例。" loading="lazy"></a><figcaption>初值100、末值94、收2；未計利息的簡例。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「損益反號才是正損失」：確認收現金不會被當成損失。 再回答本單元問題：全部情境獲利時，負的ES代表程式錯嗎？</p></div>

**練習：**全部情境獲利時，負的ES代表程式錯嗎？

<details><summary>展開解析</summary>

不代表。按正損失口徑，最差尾端仍有收益時ES可以為負；硬截零會改寫風險量尺。

</details>

## 來源與適用範圍

[BIS：Basel Framework, Market Risk](https://www.bis.org/committees/bcbs/basel-framework/standard/mar)。2026-12-04核對官方框架入口；監理ES包含流動性期間、壓力校準與核准條件，簡化教學ES不能宣稱監理合規，各地實施時間另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
