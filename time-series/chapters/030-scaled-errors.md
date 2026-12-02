# MASE、RMSSE與百分比誤差的陷阱

跨序列比較需交代標準化分母，尤其不能偷用測試變動來定尺度。

## 用訓練季節差分作尺度
訓練長度$T>m$，以季節週期$m$建立
$$
s_1=\frac1{T-m}\sum_{t=m+1}^{T}|y_t-y_{t-m}|,\quad
s_2=\frac1{T-m}\sum_{t=m+1}^{T}(y_t-y_{t-m})^2.
$$
保留資料的兩個尺度化指標為
$$
\operatorname{MASE}=\frac{\operatorname{MAE}}{s_1},\qquad
\operatorname{RMSSE}=\frac{\operatorname{RMSE}}{\sqrt{s_2}}.
$$
分母只讀訓練，並需明列每折重算或固定尺度政策；分母為零時未定義。例如訓練差分皆1、保留MAE為2，MASE便是2。
## 百分比不是通用解答
MAPE需要除以實際值，零值會失效，小值可支配平均，負值也使百分比語意困難。sMAPE對兩者都為零仍需明列慣例；不同文獻和軟體版本可能使用不同定義。
若用總絕對誤差除總量，仍需說明是否取實際絕對值、如何權重和哪些期間納入。單一整體分數可能掩蓋小序列、短缺事件或長步長退化。先選有意義且可重算的尺度，再決定如何跨序列與原點聚合。

## MAPE：分母必須非零
對$n$個實際值$y_i\ne0$的對齊預測，常用百分比定義為
$$
\operatorname{MAPE}=\frac{100}{n}\sum_{i=1}^n\left|\frac{y_i-\hat y_i}{y_i}\right|.
$$
通常在正值資料上談相對偏離。例如實際10、預測8，該點是20%；實際接近零時會給出非常大的權重。負值時雖可作代數計算，實際百分比語意仍需另外說明。
## sMAPE：先約定零分母與縮放
本節選擇常見0至200的版本：
$$
\operatorname{sMAPE}=\frac{100}{n}\sum_{i=1}^n
\frac{2|y_i-\hat y_i|}{|y_i|+|\hat y_i|}.
$$
各項分母需正；若兩者皆零，本節明定該項貢獻0，使用其他慣例需另外標示。實際10、預測8，此版本約22.222%，不等於MAPE20%；部分工具使用另一縮放，不能直接比較。
## WAPE：聚合後仍有權重選擇
若$\sum_i|y_i|>0$，本節明定
$$
\operatorname{WAPE}=100\frac{\sum_i|y_i-\hat y_i|}{\sum_i|y_i|}.
$$
實際10、20，預測8、25，得到$100\times7/30\approx23.333\%$。它避免逐點零值除法，卻仍會讓大量級主導；全為零時未定義，不能隨意加小常數。這些指標是本課明列定義，不假稱所有套件的同名函式都相同。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/22.svg" target="_blank" rel="noopener" aria-label="放大MAE與RMSE對大誤差的敏感度不同"><img src="assets/figures/22.svg" alt="三個誤差0、0、9，MAE3而RMSE約5.196。" loading="lazy"></a><figcaption>指標單位與原結果相同；比較不同序列尺度需合適標準化與權重。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「MASE、RMSSE與百分比誤差的陷阱」：指出平方誤差為何讓大偏離更有影響。再回答：訓練序列在指定季節差分下全為零，MASE分母怎麼辦？</p></div>

**練習：**訓練序列在指定季節差分下全為零，MASE分母怎麼辦？

<details><summary>展開解析</summary>

應保留未定義並改報原尺度或其他有意義指標，不以任意極小常數製造看似精確的分數。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py metrics`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://otexts.com/fpp3/toolbox.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
