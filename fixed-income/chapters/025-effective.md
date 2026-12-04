# 有效期間與曲線式敏感度

先說明改的是哪條曲線，現金是否重新預測。

## 有效風險的中央差分

基準曲線上下移 $h>0$，模型按同一規則重估得 $P_-,P_+$，原價 $P_0>0$：

$$D_{\mathrm{eff}}=\frac{P_--P_+}{2P_0h},\quad C_{\mathrm{eff}}=\frac{P_-+P_+-2P_0}{P_0h^2}.$$

若上下10基點，原價100、降率價100.5、升率價99.5，有效期間5。只有三個價格不表示模型已處理所有選擇權；需問每次重估如何改現金。
## 固定現金的連續平移

本課曲線節點採連續零息率，平行加一個 $z$時，固定現金的解析期間：

$$D_z=\frac{\sum_i t_iCF_iD(t_i)}P.$$

五年零息為5。它不同於年有效YTM5%時修正期間4.7619，差異來自利率參數，不應被誤報成程式錯誤。
## 選擇權的要求

若利率改變會誘發贖回或提前還款，重估必須重建相關現金。只把既有現金折現兩次，算出的是固定現金曲線風險，不能自稱已完成含選擇權有效期間。
## 本課的命名

BondBench記錄連續曲線平移風險及中央DV01，選擇權章節另解釋模型需求，未校準真實贖回或房貸行為。有限差分步長也會造成近似誤差，報告需列步長、曲線及現金規則。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/19.svg" target="_blank" rel="noopener" aria-label="放大改變的利率參數決定duration"><img src="assets/figures/19.svg" alt="改變的利率參數決定duration。連續零息平移與名目年YTM不是同一參數，不能無說明互換。" loading="lazy"></a><figcaption>連續零息平移與名目年YTM不是同一參數，不能無說明互換。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「改變的利率參數決定duration」：說明兩個數字不同為何不一定是錯誤。再回答本單元問題：五年零息的連續平移期間5，為何可不同於YTM修正期間？</p></div>

**練習：**五年零息的連續平移期間5，為何可不同於YTM修正期間？

<details><summary>展開解析</summary>

兩者對不同利率參數求敏感度；先換口徑，不能直接視為矛盾。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py keyrates`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[CFA Institute：Curve-Based Risk Measures](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/curve-based-and-empirical-fixed-income-risk-measures)。正式2026參考頁，非官方認證課程；本課自行推導與驗算，有限變動近似仍有誤差。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
