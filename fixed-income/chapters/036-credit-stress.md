# 基準、信用與流動性的聯合變動

風險不是把互不相干的好情境相加。

## 簡化雙風險近似

若基準利率和連續利差各有金額敏感度 $DV01_r,CS01$，變動量以基點 $\Delta b_r,\Delta b_s$表示：

$$\Delta P\approx-DV01_r\Delta b_r-CS01\Delta b_s.$$

兩者各100，基準降50、利差升150，近似損失10000。即使基準降息有利，信用擴大仍可能占上風。這是局部近似，現金、違約和高階風險未全處理。
## 壓力情境成套

需求下降可能同時影響發行人現金、利差、流動性、可借額度和擔保品價格。不能只假設利率下降而維持所有信用及資金條件最有利，再稱全面衰退壓力。情境要有理由並保持內部一致。
## 回收與資金

違約可能延遲本金回收，正好與自身需要現金的時間衝突。帳面價值損失和保證金或還本需求也不同，兩張表需同時看。以利率期貨避險通常不能直接抵銷發行人違約。
## 模型範圍

本課聯合風險在圖文及政策清單中列出，完整BondBench只驗證固定現金的曲線情境。沒有假裝三十六組曲線重估已含信用、違約和流動性。報告把已執行項目與待補模型分列，避免以情境數量代替風險完整性。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/27.svg" target="_blank" rel="noopener" aria-label="放大信用遷移與流動性"><img src="assets/figures/27.svg" alt="信用遷移與流動性。價格、資金和權利都需檢查，評級不是全部風險保證。" loading="lazy"></a><figcaption>價格、資金和權利都需檢查，評級不是全部風險保證。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「信用遷移與流動性」：選一列，說明為何最後沒違約仍可損失。再回答本單元問題：DV01與CS01各100，基準降50bp、利差升150bp，近似損益？</p></div>

**練習：**DV01與CS01各100，基準降50bp、利差升150bp，近似損益？

<details><summary>展開解析</summary>

負10000，還需考慮高階、違約與流動性；不是精確完整壓力值。

</details>

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
