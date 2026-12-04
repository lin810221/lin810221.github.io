# VaR回測、例外與資料分離

回測應使用當時可得的風險預測。

## 先理解這個問題

每期先存當時VaR預測，下一期再觀察一致口徑的實際損失，形成例外序列。資料清理、重估與預測版本都要可追溯，不能事後用更新模型覆蓋舊預測。例外次數符合期望也不代表模型正確，例外集中或漏掉費用都可能藏問題。

## 定義、單位與條件

$$
I_t=\mathbf1\{L_t>\operatorname{VaR}_{\alpha,t-1}\},\quad \widehat p=\frac{1}{n}\sum_{t=1}^n I_t,\quad \mathbb E\!\left[\sum I_t\right]=n(1-\alpha)
$$

最後期望需模型校準且連續分布等條件；本課例外採嚴格大於。離散分布有門檻質量時，例外率可能小於名目尾率，不能直接套同一等式判失敗。

## 手算與情境判讀

假設250個不重疊日預測、99%水準，理想條件下預期2.5次例外，並非必須恰好2或3次。若只看4個合成情境的結果，無法建立同樣的覆蓋推論。

## 使用邊界與檢查

應另查例外是否群聚、預測期間重疊、部位改變與乾淨或實際損益口徑。課程教回測設計，不用合成路徑宣稱已通過正式監理回測或模型核准。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/41.svg" target="_blank" rel="noopener"><img src="assets/figures/41.svg" alt="回測資訊必須先於實際損失；合成情境不是具有統計代表性的歷史回測。" loading="lazy"></a><figcaption>合成情境不是具有統計代表性的歷史回測。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「回測資訊必須先於實際損失」：沿時序找出不得覆寫的預測。 再回答本單元問題：實際損失剛好等於VaR，本課算例外嗎？</p></div>

**練習：**實際損失剛好等於VaR，本課算例外嗎？

<details><summary>展開解析</summary>

不算，本課採嚴格大於；離散分布在門檻有質量時尤其要保存這個規格並調整解讀。

</details>

## 來源與適用範圍

[BIS：Basel Framework, Market Risk](https://www.bis.org/committees/bcbs/basel-framework/standard/mar)。2026-12-04核對官方框架入口；監理ES包含流動性期間、壓力校準與核准條件，簡化教學ES不能宣稱監理合規，各地實施時間另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
