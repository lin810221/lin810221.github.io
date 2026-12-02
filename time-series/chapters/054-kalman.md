# Kalman預測與更新：先驗、創新與增益

新觀測應更新多少，取決於狀態不確定與量測雜訊的相對大小。

## 一般線性更新
給定前期過濾均值$m$與共變異$P$，先算
$$
a^-=Fm,\quad P^-=FPF^\top+Q,\quad
v=y-Ha^-,\quad V=HP^-H^\top+R.
$$
若創新共變異$V$可適當求解，增益與更新為
$$
K=P^-H^\top V^{-1},\quad m^+=a^-+Kv,\quad
P^+=(I-KH)P^-.
$$
實作通常用線性求解和更穩定共變異形式，不直接依賴大型矩陣反解。
## 可精確手算的局部水準
取$F=H=1,Q=0,R=1$，初始均值0、變異1，看到值2：增益0.5、更新均值1、變異0.5。量測$R$越大，其他條件不變時新觀測權重越小。
核心定義每格先加$Q$再處理觀測，因此初始狀態位於第一格之前；這個索引約定會影響第一期結果。濾波需要正確模型與參數，增益本身不是對任何資料品質的通用評分。

## 圖解閱讀與自測

<figure class="tp-figure"><a href="assets/figures/40.svg" target="_blank" rel="noopener" aria-label="放大Kalman增益平衡狀態不確定與量測雜訊"><img src="assets/figures/40.svg" alt="先驗變異1時，量測變異增加，對新觀測的權重下降。" loading="lazy"></a><figcaption>增益的大小不是對資料品質的通用評分，取決於指定狀態模型。</figcaption></figure>

<div class="tp-task"><strong>讀圖任務</strong><p>「Kalman預測與更新：先驗、創新與增益」：區分量測變異R、狀態創新Q與估計不確定性P。再回答：先驗變異1、量測變異1、先驗均值0，觀察2後的均值和變異是多少？</p></div>

**練習：**先驗變異1、量測變異1、先驗均值0，觀察2後的均值和變異是多少？

<details><summary>展開解析</summary>

增益0.5，更新均值1、變異0.5。若量測變異變大，其他條件不變時更新權重會變小。

</details>

## 選讀：獨立重算

完整解壓程式包，在 `examples` 執行 `python run_models.py kalman`。核心閱讀不需程式；標準函式庫入口與需要安裝鎖版套件的入口，見程式包說明。

## 來源與實作範圍

[原作者或官方方法資料](https://www.statsmodels.org/stable/examples/notebooks/generated/statespace_forecasting.html)；查核2026-12-02。本文為原創教學與算例，來源出版年、線上修訂和套件正式版分開記錄，見[版本與來源](#096-sources)。解析模型、合成實算與真實業務表現各自標示；公式的條件不可由程式成功取代。
