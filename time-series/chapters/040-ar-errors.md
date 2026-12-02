# 回歸加AR誤差與直接加lagY

兩種表示有時可轉換，但參數限制、外生項與常數語意並不相同。

## 先寫出誤差模型
回歸加AR1誤差可表示為
$$
Y_t=X_t^\top\beta+\eta_t,\qquad \eta_t=\phi\eta_{t-1}+\varepsilon_t.
$$
代入後同時出現$X_t$與$X_{t-1}$的受限係數，因此不等於任意自由加入一個lagY的回歸。外生設計與創新需具相應條件，預測用途也不自動支持介入解讀。
## 不同API的常數要核對
在單純AR1下，$Y_t=c+\phi Y_{t-1}+\varepsilon_t$的長期均值是$c/(1-\phi)$。若改寫為$Y_t=\mu+\eta_t$、誤差遵循AR1，回歸常數則直接是$\mu$。statsmodels的ARIMA與SARIMAX對trend和回歸參數有不同表示，不能直接拿同名常數數值比較。
本課dynamic入口明確使用SARIMAX的`trend='c'`和已知日曆exog，再用`get_forecast`供應相同欄位順序的未來設計。它回傳指定模型下的條件區間，沒有把外生預測誤差或所有結構不確定性自動納入。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/30.svg" target="_blank" rel="noopener" aria-label="放大回歸加AR誤差描述殘留時間相依"><img src="assets/figures/30.svg" alt="預測均值由已知設計列與當前誤差狀態合成。" loading="lazy"></a><figcaption>預測回歸係數不是自動的介入效果；statsmodels不同類別的trend語意也需核對。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「回歸加AR誤差與直接加lagY」：不要把單純加lagY與AR誤差模型視為相同參數化。再回答：AR1常數c等於長期均值嗎？</p></div>

**練習：**AR1常數c等於長期均值嗎？

<details><summary>展開解析</summary>

一般不是。以c加phi乘lagY的表示，平穩長期均值為c除以1減phi；回歸均值參數化則不同。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py dynamic`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://www.statsmodels.org/stable/examples/notebooks/generated/statespace_forecasting.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
