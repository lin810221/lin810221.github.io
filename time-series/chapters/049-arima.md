# ARIMA：對差分後序列建模

整合階數描述如何從水準走到可用的ARMA結構，回到水準預測時仍需保留累積誤差。

## 差分與ARMA的結合
非季節ARIMA可寫成
$$
\Phi(B)(1-B)^dY_t=c+\Theta(B)\varepsilon_t.
$$
$p,q$分別為AR、MA階數，$d$為非負整數差分階數；模型還需指定常數、趨勢、初始化、創新分布與根的限制。差分只處理指定整合結構，不代表所有轉折和季節都已消失。
## 常數與漂移不能混用
當$d=1$時，差分方程中的非零平均可累積成水準漂移；API若把trend視為水準回歸設計，允許的trend階數又不同。不能把無差分ARIMA的常數選項照搬到所有$d$，再期待同樣語意。
本課實算入口以SARIMAX狀態空間形式擬合非季節ARIMA，保留收斂狀態與條件區間；正式`ARIMA`類別也應從`statsmodels.tsa.arima.model`匯入，不用已淘汰的舊類別。差分階數、模型狀態與最終預測尺度需一併記錄。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/37.svg" target="_blank" rel="noopener" aria-label="放大隨機漫步水準預測平坦，區間仍會變寬"><img src="assets/figures/37.svg" alt="已知創新SD1，均值固定最後值，90%半寬隨平方根h增加。" loading="lazy"></a><figcaption>常態創新和已知參數下的解析區間；不能直接外推到任意ARIMA。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「ARIMA：對差分後序列建模」：避免把水平的點預測誤讀成確定不變。再回答：ARIMA中的d與AR階數p，是否只是兩種相同的lag數？</p></div>

**練習：**ARIMA中的d與AR階數p，是否只是兩種相同的lag數？

<details><summary>展開解析</summary>

不同。d指定差分運算，p指定差分後的自我迴歸階數，會改變平穩結構、回轉和長步長不確定性。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py arima`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://www.statsmodels.org/stable/generated/statsmodels.tsa.arima.model.ARIMA.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
