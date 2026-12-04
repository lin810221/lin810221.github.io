# 折現與預測曲線為何要分開

契約、擔保與參考率決定曲線用途。

## 一般已給定輸入的交換

在無其他估值調整的教學框架，折現因子 $D_i>0$、年分數 $\alpha_i>0$、已給定相容預測率 $F_i$，收固定價值：

$$V_{rec}=N\sum_iD_i\alpha_i(K-F_i).$$

兩年年付因子0.97、0.94，預測4%、4.5%，K4%、名目100，價值負0.47。不能把這裡浮動腿無條件改成一減末期因子。
## 曲線的角色

擔保協議的計息、幣別、指標和市場工具可能使預測與折現採不同曲線。這是模型和契約問題，不是任意挑一條低率增加價值。若有跨幣別擔保或資金限制，還需相容基差及調整。
## 平價率

在上述輸入固定下，平價率為折現浮動率的年金加權：

$$K_{par}=\frac{\sum_iD_i\alpha_iF_i}{\sum_iD_i\alpha_i}.$$

這只是給定預測及折現的結果，不是從原始OIS和其他市場報價自動校準出全部曲線。
## 實作界線

程式提供輸入已給定的多曲線支付算術，未建完整OIS日曆、基差校準、CSA或XVA引擎。市場若使用不同條款，先核對資料與方法，再決定能否比較；不能把單曲線示例包裝成所有現代利率交易的正式定價。

## 圖解與實作任務

<figure class="fi-figure"><a href="assets/figures/39.svg" target="_blank" rel="noopener" aria-label="放大原固定率不變，交換價值會變"><img src="assets/figures/39.svg" alt="原固定率不變，交換價值會變。規則年付單曲線示例；不含已進期間、CSA及XVA完整調整。" loading="lazy"></a><figcaption>規則年付單曲線示例；不含已進期間、CSA及XVA完整調整。</figcaption></figure>

<div class="fi-task"><strong>讀圖任務</strong><p>讀「原固定率不變，交換價值會變」：比較升率和降率對收固定的方向。再回答本單元問題：因子0.97、0.94，預測4%、4.5%，固定4%、100名目，收固定價值？</p></div>

**練習：**因子0.97、0.94，預測4%、4.5%，固定4%、100名目，收固定價值？

<details><summary>展開解析</summary>

負0.47；這裡預測與折現分開，不能直接套單曲線望遠鏡公式。

</details>

## 選讀：離線重算

核心閱讀不需程式；完整解壓程式包，在 `examples` 執行 `python run_examples.py multicurve`。只驗算明示假設，不連帳戶、不把原創情境當市場回測或可成交報價。

## 來源與使用邊界

[CME：Understanding Convexity Bias](https://www.cmegroup.com/education/courses/understanding-stir-futures/understanding-convexity-bias.html)。期貨與交換有付款及保證金時點差異；不是單靠100減價格就能完成交換曲線校準。查核2026-12-04。課文、圖解與金額為原創情境，不是即時行情、商品推薦或正式交易估值。實際證券需核對幣別、交割、權利、契約及當地制度。理論假設、已執行計算與尚未實作功能分開記錄。[完整來源與版本](#080-sources)。
