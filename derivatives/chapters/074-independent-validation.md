# 獨立模型驗證與變更管理

作者自測、獨立檢查和核准用途分開。

## 先理解這個問題

模型擁有人負責資料與實作，獨立驗證者檢查概念、計算、用途與限制，核准者決定允許在哪些情況使用。版本改動不只限程式碼，報價來源、曲線、日數與模型假設都可能改變結果；應有變更說明、基準比較與回復方案。

## 定義、單位與條件

$$
\varepsilon_{\mathrm{relative}}=\frac{|V_{\mathrm{new}}-V_{\mathrm{reference}}|}{\max(1,|V_{\mathrm{reference}}|)}
$$

分母的1是明示尺度保護，僅適用已統一貨幣單位的示例；實際容許誤差需按用途制定。誤差小只表示數值接近，不能取代模型適用性與資料品質判斷。

## 手算與情境判讀

新版若在普通輸入完全一致，卻把零波動Greeks由未定義變成零，仍屬重要行為改變。驗證應保留退化、負利率、低Vega、無效權重與缺資金等案例，不只跑常見點。

## 使用邊界與檢查

本課提供73項計算測試、不同算法參考與來源輸出雜湊，但沒有正式機構核准。教材後續更新需同步來源、實作、讀圖、練習與離線包，避免網頁與下載內容分離。

## 圖解與讀圖任務

<figure class="dv-figure"><a href="assets/figures/56.svg" target="_blank" rel="noopener"><img src="assets/figures/56.svg" alt="獨立驗證與模型變更的責任；BSM、CRR和模擬一致主要驗證數值，不消除共同模型假設風險。" loading="lazy"></a><figcaption>BSM、CRR和模擬一致主要驗證數值，不消除共同模型假設風險。</figcaption></figure>

<div class="dv-task"><strong>讀圖任務</strong><p>讀圖「獨立驗證與模型變更的責任」：追蹤誰撰寫、誰檢查、誰核准用途。 再回答本單元問題：只改曲線來源、不改函數，需要模型變更評估嗎？</p></div>

**練習：**只改曲線來源、不改函數，需要模型變更評估嗎？

<details><summary>展開解析</summary>

需要。輸入定義、時間與品質可能改變估值和風險，即使程式行數不變，模型使用行為也可能不同。

</details>

## 來源與適用範圍

[BIS：Basel Framework, Market Risk](https://www.bis.org/committees/bcbs/basel-framework/standard/mar)。2026-12-04核對官方框架入口；監理ES包含流動性期間、壓力校準與核准條件，簡化教學ES不能宣稱監理合規，各地實施時間另查。 查核日2026-12-04。模型公式與市場條款分開核對；完整版本與限制見[來源索引](#080-sources)。
