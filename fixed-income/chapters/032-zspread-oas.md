# Z-spread、OAS與模型依賴

一個利差數字，需要對應完整定價假設。

## 固定現金Z-spread

給定正承諾現金 $CF_i$、日期 $t_i>0$及基準因子 $D(t_i)$，連續Z-spread $s$使：

$$P_{\mathrm{market}}=\sum_iCF_iD(t_i)e^{-st_i}.$$

一年承諾100、因子0.97、市價95，利差約2.0834%，即約208.34基點。它是所定模型的價格調整，不等於有證據的實體違約率。
## 選擇權調整利差

OAS在含適當利率及行使模型的估值中求一個調整量，使模型價格配市場。若贖回、提前還款、波動或曲線模型不同，得到的OAS也可能不同；不是從Z-spread機械減一個固定百分比就完成。
## 避免重複信用損失

若已在現金中用風險中性存續與回收處理信用，還額外加入的利差需有理由，不能把同一違約損失重扣。價格擬合也不能保證模型唯一或所有參數被資料識別。
## 實作界線

本課實作固定正現金的連續Z-spread二分求解，測試用已知利差生成價格再反解。沒有校準OAS、利率樹或真實房貸行為，報告不可把這個工具命名為完整含權債引擎。對沒有合格括界或非法現金，保留不適用。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/24.svg" target="_blank" rel="noopener" aria-label="放大Z-spread與固定承諾現金"><img src="assets/figures/24.svg" alt="Z-spread與固定承諾現金。固定基準曲線及現金；含權工具需行使與波動模型。" loading="lazy"></a><figcaption>固定基準曲線及現金；含權工具需行使與波動模型。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「Z-spread與固定承諾現金」：說明這條線為何不能直接用於MBS的OAS。再回答本單元問題：一年100、因子0.97、市價95，連續Z-spread約多少？</p></div>

**練習：**一年100、因子0.97、市價95，連續Z-spread約多少？

<details><summary>展開解析</summary>

約2.0834%，約208.34基點；不是實體違約機率。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py spread`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[CFA Institute：Credit Default Swaps](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/credit-default-swaps)。正式2026公開參考頁；只介紹契約及受限信用模型，不宣稱完整CDS報價引擎。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
