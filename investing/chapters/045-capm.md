# CAPM與系統風險定價

模型把預期超額報酬連到市場共變動，而非總波動全部。

## 定價關係

$$E[R_i]=r_f+\beta_i(E[R_m]-r_f).$$

$r_f$與市場預期報酬同期間，$\beta_i$可正可負。無風險2%、市場7%、beta1.2，模型必要報酬8%。這是均衡假設下關係，不是該股票下年保證賺8%，也不是估值和選股的完整答案。
## beta的母體定義

$$\beta_i=\frac{\operatorname{Cov}(R_i,R_m)}{\operatorname{Var}(R_m)}.$$

市場變異須正；樣本可用同頻率配對估計。共變異0.024、市場變異0.02，beta1.2。估計窗口、基準與貨幣會改結果，零市場波動時未定義；不是隨便用一條股價線斜率便有同樣意義。
## 模型假設與可檢驗性

典型CAPM涉及單期平均變異、共同資訊或預期、可交易與借貸等假設，真實市場可能偏離。理論市場組合比某一股票指數更廣，實證常只能用代理基準。模型與代理同時有問題時，不能只把偏離全歸某一因素。
## 放進配置的用途

它幫助區分市場曝險與個別風險，並提供討論必要報酬和alpha的基準。低beta不代表低信用、流動性或尾端風險；高beta也不保證較高實現報酬。以明示模型提出問題，保留實證與替代模型的限制。

## 圖解與實作任務

<figure class="iv-figure"><a href="assets/figures/34.svg" target="_blank" rel="noopener" aria-label="放大CAPM是條件定價關係"><img src="assets/figures/34.svg" alt="CAPM是條件定價關係。橫軸beta，縱軸預期必要報酬／%；數值由圖說的明示假設計算。" loading="lazy"></a><figcaption>beta1.2對應8%；不是下一期保證，也不包含所有風險。</figcaption></figure>

<div class="iv-task"><strong>讀圖任務</strong><p>讀「CAPM是條件定價關係」：讀出座標、方向與變化，說明這是條件模型而非未來預測。再回答本單元問題：無風險2%、市場預期7%、beta1.2，CAPM多少？</p></div>

**練習：**無風險2%、市場預期7%、beta1.2，CAPM多少？

<details><summary>展開解析</summary>

8%，是條件模型的預期或必要率，不是保證實現報酬。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py capm`。只驗算明示假設，不連帳戶、不下單、不把合成資料當成歷史市場。

## 來源與使用邊界

[MIT OCW：The CAPM and APT](https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/pages/video-lectures-and-slides/the-capm-and-apt/)。均衡模型與實證估計分開；不是報酬保證。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定商品推薦或正式稅務計算。閱讀實際產品仍須核對當期公開說明書、交易限制與自身資金責任。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
