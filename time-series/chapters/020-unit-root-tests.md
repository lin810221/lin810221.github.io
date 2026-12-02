# ADF與KPSS：不同虛無、不同錯誤風險

檢定是證據的一部分，p值不會替你決定唯一正確的差分和確定項。

## ADF檢查單位根虛無
一個常見ADF迴歸是
$$
\Delta y_t=a+bt+\gamma y_{t-1}+\sum_{j=1}^{p}\delta_j\Delta y_{t-j}+u_t.
$$
在相應條件下檢查$H_0:\gamma=0$，其參考分布不是普通OLS的t分布。是否包含常數或趨勢、增廣lag與樣本範圍都會影響結論；不拒絕不等於證明有單位根。
## KPSS從另一個方向檢查
KPSS以水準或趨勢平穩為虛無，常用殘差累積和$S_t$與長期變異估計$\hat\omega^2$形成
$$
\operatorname{KPSS}=\frac{\sum_{t=1}^n S_t^2}{n^2\hat\omega^2}.
$$
長期變異帶寬、確定項和轉折也會影響結果。兩檢定若都不拒絕，可能是資訊不足；都拒絕，也可能是轉折或模型限制不合，並非邏輯上必須有一個軟體壞掉。
本課實際呼叫`adfuller`與`kpss`，保存統計量、p值和警告。表格外的p值界限需解釋為截斷或範圍資訊，不把顯示的端點冒稱精確機率。正式預測還需回到圖形、模型根與滾動評估。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/14.svg" target="_blank" rel="noopener" aria-label="放大AR1與隨機漫步的預測變異有不同極限"><img src="assets/figures/14.svg" alt="AR1變異趨近有限值；隨機漫步變異隨步長線性增長。" loading="lazy"></a><figcaption>只含創新誤差；估參與結構轉折可能增加真實預測不確定性。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「ADF與KPSS：不同虛無、不同錯誤風險」：比較創新變異相同時，長步長不確定性的差異。再回答：ADF與KPSS的虛無是否相同？兩者不拒絕能否當作平穩的確證？</p></div>

**練習：**ADF與KPSS的虛無是否相同？兩者不拒絕能否當作平穩的確證？

<details><summary>展開解析</summary>

虛無不同：ADF通常是單位根，KPSS是指定確定項下的平穩。有限資料不拒絕都不是確證。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py stationarity`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.adfuller.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
