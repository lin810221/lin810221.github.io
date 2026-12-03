# VaR、Expected Shortfall與尾端定義

分位門檻與超過門檻後的平均損失，不能混為最大可能損失。

## 先固定損失符號

令損失$L=-R$，歷史分位法採排序後最近秩：

$$VaR_\alpha=L_{(\lceil\alpha T\rceil)}.$$

$T\ge1$為樣本數，$0<\alpha<1$；本例單期且不作常態外推。報酬10%、負10%、5%、負2%，損失排序負10%、負5%、2%、10%，75%VaR為2%。它不是最大損失，也不是保證75%未來都落在某範圍。
## 尾端平均損失

$$ES_\alpha=\frac1{1-\alpha}\int_\alpha^1 Q_L(u)\,du.$$

$Q_L$為損失分位函數。上述樣本75%ES為最壞一筆10%；若尾端質量跨過邊界，按比例取邊界觀測，不用隨意多取一筆平均。有限樣本方法有不同慣例，報告需附算法、頻率、幣別及信心水準。
## 情境不會自動完整

歷史樣本沒有出現的危機，不會靠歷史VaR自行生出來；小樣本的95%尾端可能幾乎只靠一筆。損失可以為負，代表該分位仍為獲利，不要在沒有說明下截成零。槓桿、流動性和跳躍可能需要其他模型。
## 連同壓力測試使用

比較股債同跌、匯率與提款衝擊，並列出資料缺口及相關性可能改變。VaR和ES是明示分配下的摘要，不替代資金管理，也不是可以放心虧到某數字才反應的交易指令。

## 圖解與實作任務

<figure class="iv-figure"><a href="assets/figures/12.svg" target="_blank" rel="noopener" aria-label="放大風險量數各問不同問題"><img src="assets/figures/12.svg" alt="表格：風險量數各問不同問題。回撤、110降88：負20%、相對歷史高點；75%歷史VaR、損失2%、指定排序門檻；75%歷史ES、損失10%、最壞四分之一平均" loading="lazy"></a><figcaption>VaR及ES用10%、負10%、5%、負2%四期樣本；不是未來最大損失。</figcaption></figure>

<div class="iv-task"><strong>讀圖任務</strong><p>讀「風險量數各問不同問題」：逐列辨識假設、定義與限制，說明哪些數字不能直接互換。再回答本單元問題：上述四期樣本的75%VaR與ES？</p></div>

**練習：**上述四期樣本的75%VaR與ES？

<details><summary>展開解析</summary>

損失口徑VaR2%、ES10%；兩者都不是未來最大可能損失。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py tail`。只驗算明示假設，不連帳戶、不下單、不把合成資料當成歷史市場。

## 來源與使用邊界

[MIT OCW：Portfolio Theory](https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/pages/video-lectures-and-slides/portfolio-theory/)。經典理論參考，非2026新發現；課文、圖與算例為原創。查核2026-12-03。課文、圖解與金額為原創教學情境，並非特定商品推薦或正式稅務計算。閱讀實際產品仍須核對當期公開說明書、交易限制與自身資金責任。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
